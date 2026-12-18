#!/usr/bin/env bash
# ==============================================================================
# 번역 품질 자동 검사 스크립트 (Translation Quality Checker)
#
# 사용법:
#   ./scripts/translation-check.sh <번역파일> [--verbose]
#
# 검사 항목:
#   1. ~합니다/하였습니다 체 사용 검사 (해라체 위반)
#   2. '~에 의해' 번역투 검사
#   3. '~에 있어서' 번역투 검사
#   4. '~에 관하여' 번역투 검사
#   5. '~인 중이다' 진행형 남용 검사
#   6. 명사형 종결(-함, -임) 검사
#   7. '은/는' 과다 사용 검사 (문장당 2회 초과)
#   8. 쌍반점(;) 사용 검사
#   9. 불필요한 쌍점(:) 사용 검사 (한글 앞 쌍점)
#   10. 영어 물결표 그대로 사용 검사
#   11. PDF 그림/이미지 OCR 블록 형식 검사
#
# 종료 코드:
#   0 - 모든 검사 통과 (또는 경고만 있음)
#   1 - 위반 사항 발견
# ==============================================================================

set -o pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"

# ANSI 색상
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

VERBOSE=false
TOTAL_VIOLATIONS=0
WARNINGS=0

usage() {
    echo "사용법: $0 <번역파일> [--verbose]"
    echo ""
    echo "인자:"
    echo "  <번역파일>   검사할 번역 파일 경로"
    echo "  --verbose    상세 출력 모드"
    exit 1
}

# 인자 파싱
TRANSLATION_FILE=""
for arg in "$@"; do
    case "$arg" in
        --verbose) VERBOSE=true ;;
        --help|-h) usage ;;
        *) TRANSLATION_FILE="$arg" ;;
    esac
done

if [ -z "$TRANSLATION_FILE" ]; then
    echo -e "${RED}오류: 번역 파일 경로를 입력하라.${NC}"
    usage
fi

if [ ! -f "$TRANSLATION_FILE" ]; then
    echo -e "${RED}오류: 파일을 찾을 수 없다: $TRANSLATION_FILE${NC}"
    exit 1
fi

echo -e "${CYAN}══════════════════════════════════════════════${NC}"
echo -e "${CYAN}  번역 품질 검사: $(basename "$TRANSLATION_FILE")${NC}"
echo -e "${CYAN}══════════════════════════════════════════════${NC}"
echo ""

# --- 헬퍼 함수 ---
check_pattern() {
    local pattern="$1"
    local description="$2"
    local color="$3"
    local is_warning="${4:-false}"

    local matches
    matches=$(grep -n -E "$pattern" "$TRANSLATION_FILE" 2>/dev/null || true)

    if [ -n "$matches" ]; then
        local count
        count=$(echo "$matches" | wc -l | tr -d ' ')
        if [ "$is_warning" = true ]; then
            echo -e "${YELLOW}⚠ 경고: ${description}${NC}"
            echo -e "  ${YELLOW}→ ${count}건 발견${NC}"
            WARNINGS=$((WARNINGS + count))
        else
            echo -e "${RED}● 위반: ${description}${NC}"
            echo -e "  ${RED}→ ${count}건 발견${NC}"
            TOTAL_VIOLATIONS=$((TOTAL_VIOLATIONS + count))
        fi
        if [ "$VERBOSE" = true ]; then
            echo ""
            echo "$matches" | while IFS= read -r line; do
                echo -e "  ${color}${line}${NC}"
            done
            echo ""
        fi
    else
        if [ "$is_warning" = true ]; then
            echo -e "  ${GREEN}✓ ${description} — 문제 없음${NC}"
        else
            echo -e "  ${GREEN}✓ ${description}${NC}"
        fi
    fi
}

check_section_header() {
    local title="$1"
    echo ""
    echo -e "${CYAN}▶ ${title}${NC}"
}

check_ocr_figure_blocks() {
    local output count details
    output=$(awk '
        function trim(value) { gsub(/^[[:space:]]+|[[:space:]]+$/, "", value); return value }
        function fail(message) { print FNR ": " message; errors++ }
        /^<<그림 시작>$/ { fail("잘못된 그림 시작 표식: <<그림 시작>> 사용"); next }
        /^<<그림 시작>>$/ { if (inside) fail("닫히지 않은 그림 블록 뒤에 새 블록 시작"); inside=1; start=FNR; arrows=0; no_text=0; caption=0; next }
        /^<<그림 끝>>$/ {
            if (!inside) { fail("시작 표식 없는 그림 끝 표식"); next }
            if (!arrows && !no_text) fail("라인 " start " 그림 블록에 번역 라인 또는 [텍스트 없음] 없음")
            if (arrows && no_text) fail("라인 " start " 그림 블록에서 [텍스트 없음]과 번역 라인을 함께 사용할 수 없음")
            if (!caption) fail("라인 " start " 그림 블록에 그림 N 캡션 없음")
            inside=0; next
        }
        inside && /\[텍스트 없음\]/ { no_text=1 }
        inside && /^그림 [0-9]+(\.[0-9]+)?:[[:space:]]*[^[:space:]]/ { caption=1 }
        inside && index($0, "->") {
            arrow_count=split($0, parts, "->"); left=trim(parts[1]); right=trim(parts[2])
            if (arrow_count != 2) fail("OCR 번역 라인은 화살표를 하나만 사용")
            else if (left == "" || right == "") fail("빈 원문 또는 번역이 있는 OCR 번역 라인")
            else arrows++
        }
        END { if (inside) fail("라인 " start " 그림 블록 닫힘 표식 없음"); print "ERRORS=" errors + 0 }
    ' "$TRANSLATION_FILE")
    count=$(printf '%s\n' "$output" | grep '^ERRORS=' | cut -d= -f2)
    details=$(printf '%s\n' "$output" | grep -v '^ERRORS=' || true)
    if [ "$count" -gt 0 ]; then
        echo -e "${RED}● 위반: PDF 그림/이미지 OCR 블록 형식${NC}"
        echo -e "  ${RED}→ ${count}건 발견${NC}"
        TOTAL_VIOLATIONS=$((TOTAL_VIOLATIONS + count))
        [ "$VERBOSE" = true ] && printf '%s\n' "$details"
    else
        echo -e "  ${GREEN}✓ PDF 그림/이미지 OCR 블록 형식${NC}"
    fi
}

check_ocr_typo() {
    local matches count
    matches=$(grep -n -E 'OCI.*(Optical Character Recognition|OCR|광학 문자|문자 인식|텍스트 인식)|(Optical Character Recognition|OCR|광학 문자|문자 인식|텍스트 인식).*OCI' "$TRANSLATION_FILE" 2>/dev/null || true)
    if [ -n "$matches" ]; then
        count=$(printf '%s\n' "$matches" | wc -l | tr -d ' ')
        echo -e "${RED}● 위반: OCR 관련 문맥의 OCI 오타${NC}"
        echo -e "  ${RED}→ ${count}건 발견${NC}"
        TOTAL_VIOLATIONS=$((TOTAL_VIOLATIONS + count))
        [ "$VERBOSE" = true ] && printf '%s\n' "$matches"
    else
        echo -e "  ${GREEN}✓ OCR 관련 OCI 오타 없음${NC}"
    fi
}

# ==============================================================================
# 검사 1: 해라체 위반 (~합니다/하였습니다 체)
# ==============================================================================
check_section_header "1. 해라체 일관성"

# 문장 종결 패턴: ~습니다, ~했습습니다 등
check_pattern "(합니다|하였습니다|입니다|였습니다|입니다만|합니다만|되겠습니다|드리겠습니다|말씀드립니다|부탁드립니다|생각합니다|확인했습니다)" \
    "해라체 위반 (~합니다/하였습니다 체 사용)" "$RED"

# ==============================================================================
# 검사 2: 번역투 — '~에 의해'
# ==============================================================================
check_section_header "2. 번역투 검사"

check_pattern "(에 의해|에 의한|에 의하여)" \
    "'~에 의해(서)' 번역투" "$RED"

# ==============================================================================
# 검사 3: 번역투 — '~에 있어서'
# ==============================================================================
check_pattern "(에 있어서|에 있어|에 있어서는)" \
    "'~에 있어서' 번역투" "$RED"

# ==============================================================================
# 검사 4: 번역투 — '~에 관하여/대하여'
# ==============================================================================
check_pattern "(에 관하여|에 관한|에 관해서|에 대하여|에 대한|에 대해)" \
    "'~에 관하여/대하여' 번역투" "$YELLOW" true

# ==============================================================================
# 검사 5: 진행형 남용 — '~인 중이다'
# ==============================================================================
check_section_header "3. 진행형 및 명목화 검사"

check_pattern "(하는 중이다|되고 있는 중이다|진행 중이다|작업 중이다)" \
    "진행형 남용 ('~하는 중이다')" "$RED"

# ==============================================================================
# 검사 6: 명사형 종결 — '-함', '-임'
# ==============================================================================
check_pattern "([가-힣](임|함|것임|사항임|상황임|목적임|원인임)[.]?[[:space:]]*$)" \
    "명사형 종결 (문장 끝 '-함', '-임')" "$RED"

# ==============================================================================
# 검사 7: '은/는' 과다 사용 (라인당 2회 초과)
# ==============================================================================
check_section_header "4. 조사 '은/는' 사용 검사"

# 각 줄에서 '은/는'이 2회 이상 사용된 줄 검사
overuse_lines=$(grep -c -E '[은는]\s' "$TRANSLATION_FILE" 2>/dev/null || true)

# 좀 더 정확한 검사: 한 줄에 '은/는'이 3회 이상 등장
if [ "$VERBOSE" = true ]; then
    echo ""
    grep -n -E '([가-힣]은[. ,]|[가-힣]는[ . ,])' "$TRANSLATION_FILE" | while IFS=: read -r line_num content; do
        count=$(echo "$content" | grep -o -E '[가-힣](은|는)' | wc -l | tr -d ' ')
        if [ "$count" -ge 3 ]; then
            echo -e "  ${YELLOW}⚠ 라인 ${line_num}: '은/는' ${count}회 사용${NC}"
            echo -e "    ${content}"
        fi
    done
fi

# ==============================================================================
# 검사 8: 쌍반점(;) 사용
# ==============================================================================
check_section_header "5. 문장 부호 검사"

check_pattern ";" \
    "쌍반점(;) 사용 (온점으로 치환 필요)" "$RED"

# ==============================================================================
# 검사 9: 불필요한 쌍점(:) 사용 — 한글 앞 쌍점 (표제/열거 맥락 외)
# ==============================================================================
check_pattern "[가-힣]:" \
    "쌍점(:) 사용 (규정 용례 확인 필요)" "$YELLOW" true

# ==============================================================================
# 검사 10: 영어식 물결표
# ==============================================================================
check_pattern "~" \
    "물결표(~) 사용" "$YELLOW" true

# ==============================================================================
# 검사 11: 번역투 및 AI 상투어 패턴 (humanize-korean 연계)
# ==============================================================================
check_section_header "6. 번역투 및 AI 상투어 검사 (humanize-korean 연계)"

check_pattern "(라고 할 수 있다|라고 볼 수 있다|수 있다고 본다)" \
    "'~라고 할 수 있다' 완곡 번역투" "$YELLOW" true

check_pattern "(에도 불구하고)" \
    "'~에도 불구하고' 번역투 ('~지만' 권장)" "$YELLOW" true

check_pattern "([가-힣]의 경우|[가-힣]의 경우에는)" \
    "'~의 경우(에는)' 번역투 (in case of 직역)" "$YELLOW" true

check_pattern "(에 기반하여|을 기반으로|를 기반으로|에 근거하여|에 기초하여)" \
    "'~에 기반하여' 번역투 (based on 직역, '~를 바탕으로'/'~로' 권장)" "$YELLOW" true

check_pattern "(를 통하여|을 통하여|를 통해서|을 통해서)" \
    "'~을 통해(서)' 번역투 (through 직역, '~로'/'동사 활용' 권장)" "$YELLOW" true

check_pattern "(되어진다|되어지고|되어지는|되어짐)" \
    "이중피동 '되어지다' (비문/AI 대표 흔적 S1)" "$RED"

check_pattern "(중요성을 가지다|의미를 가지다|영향력을 가지다|을 가지고 있다|를 가지고 있다)" \
    "'가지다(have)' 직역투 (S1)" "$YELLOW" true

check_pattern "(그것은 |그것이 |그들은 |그들의 )" \
    "영어식 대명사(it/they) 직역 남발 (S1)" "$YELLOW" true

check_section_header "7. PDF 그림/이미지 OCR 검사"
check_ocr_figure_blocks
check_ocr_typo

# ==============================================================================
# 결과 요약
# ==============================================================================
echo ""
echo -e "${CYAN}══════════════════════════════════════════════${NC}"
echo -e "${CYAN}  검사 완료${NC}"
echo -e "${CYAN}══════════════════════════════════════════════${NC}"

echo ""
echo -e "파일: ${TRANSLATION_FILE}"
echo -e "위반: ${RED}${TOTAL_VIOLATIONS}건${NC}"
echo -e "경고: ${YELLOW}${WARNINGS}건${NC}"
echo ""

if [ "$TOTAL_VIOLATIONS" -eq 0 ]; then
    echo -e "${GREEN}축하한다. 모든 검사를 통과했다.${NC}"
    exit 0
else
    echo -e "${RED}${TOTAL_VIOLATIONS}건의 위반 사항이 발견되었다.${NC}"
    echo -e "${RED}번역문을 검토하고 수정하라.${NC}"
    exit 1
fi
