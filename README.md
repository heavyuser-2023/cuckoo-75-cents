![0.75달러의 뻐꾸기 배너](assets/banner.png)

# 0.75달러의 뻐꾸기 (The $0.75 Cuckoo)

> **2026년, 어느 평범한 개발자의 추적기 — 현대 해킹 단편 소설 (전 6화 완결 · 약 3만 자)**

클리퍼드 스톨(Clifford Stoll)의 논픽션 고전 **《뻐꾸기 알(The Cuckoo's Egg)》**과 영화 **《스니커즈(Sneakers)》**에서 영감을 받아, 2026년 현재의 실제 보안·인프라 기술을 바탕으로 쓴 현대 사이버 첩보 단편 소설입니다.

---

## 무료 EPUB 3 전자책 다운로드

전자책 리더(Apple Books, 리디, 구글 플레이 북스 등)에서 표지·목차와 함께 한 번에 읽으실 수 있습니다.

- **직접 다운로드 (EPUB 3)**: [cuckoo-75-cents-v1.0.epub 내려받기](https://github.com/heavyuser-2023/cuckoo-75-cents/releases/download/v1.0/cuckoo-75-cents-v1.0.epub)
- **릴리스 페이지**: [v1.0 정식 완결판 릴리스 보기](https://github.com/heavyuser-2023/cuckoo-75-cents/releases/tag/v1.0)
- **저장소 파일 직접 보기**: [dist/cuckoo-75-cents-v1.0.epub](dist/cuckoo-75-cents-v1.0.epub)

---

## 온라인으로 바로 읽기 (Velog 전 6화 완결)

- **시리즈 모아보기**: [0.75달러의 뻐꾸기 (2026 현대 해킹 단편 소설)](https://velog.io/@heavyuser73/series/0.75%EB%8B%AC%EB%9F%AC%EC%9D%98-%EB%BB%90%EA%BE%B8%EA%B8%B0-2026-%ED%98%84%EB%8C%80-%ED%95%B4%ED%82%B9-%EB%8B%A8%ED%8E%B8-%EC%86%8C%EC%84%A4)
- **1화 (판교)**. [1,040원의 오차 (AWS · eBPF)](https://velog.io/@heavyuser73/hacking-novel-cuckoo-75-cents-ep01)
- **2화 (서울 을지로)**. [둥지 속의 알 (Ghidra · PQC)](https://velog.io/@heavyuser73/hacking-novel-cuckoo-75-cents-ep02)
- **3화 (중국 선양)**. [선양의 그림자 (딥페이크 · 4차 수집)](https://velog.io/@heavyuser73/hacking-novel-cuckoo-75-cents-ep03)
- **4화 (미국 노던 버지니아)**. [노던 버지니아의 블랙박스 (AI 에이전트)](https://velog.io/@heavyuser73/hacking-novel-cuckoo-75-cents-ep04)
- **5화 (서울)**. [재현 가능한 진실 (오픈소스 · SLSA)](https://velog.io/@heavyuser73/hacking-novel-cuckoo-75-cents-ep05)
- **6화 (최종화)**. [에필로그: 0.03달러 (+무료 EPUB · 기술 고증 노트)](https://velog.io/@heavyuser73/hacking-novel-cuckoo-75-cents-ep06)

---

## 줄거리 소개

2026년 10월 금요일 밤, 판교 테크노밸리.  
평범한 시니어 플랫폼 개발자 한도윤은 외부 인터넷을 완전히 끊어둔 AWS 프라이빗 스테이징 비용 리포트에서 매월 17일 새벽 3시마다 청구된 **0.75달러(약 1,040원)**의 미세한 오차를 발견한다.

"붕어빵도 두 마리에 천 원 안 하는데 왜 야근하냐"는 주니어의 만류를 뒤로하고 `eBPF(Tetragon)`와 `tshark`로 패킷을 추적하던 도윤은, 국내 시중 은행에 납품될 차세대 양자내성암호(`ML-KEM-768`) 라이브러리 빌드 과정에 숨겨진 백도어를 포착한다.  
사건은 서울 을지로의 레드팀을 거쳐 중국 선양, 미국 노던 버지니아로 번지며 네 나라 정보기관의 이해관계와 생각지도 못한 배후로 이어지는데…

## 작중 등장하는 실제 기술 요소

- **클라우드 & 런타임 추적**: AWS FinOps, VPC Flow Logs, `eBPF` (`Tetragon`), `tshark`, `DoH`(DNS-over-HTTPS) 비컨
- **공급망 & 암호학 공격**: XZ Utils (`CVE-2024-3094`) 스타일 테스트 픽스처(`.bin`) 빌드 시점 링커 인젝션, 양자내성암호(`ML-KEM-768`, NIST FIPS 203) `DRBG` 난수 편향 백도어(Kleptography / `NOBUS`), `Ghidra`
- **현대 사이버 첩보**: 북한 IT 위장 취업 조직(실시간 AI 딥페이크 면접 & 미국 현지 `KVM-over-IP` 노트북 팜), 중국 국가안전부(MSS) 4차 수집(4th-party collection)
- **AI 안전 & 오픈소스 방어**: 자율 사이버 에이전트의 도구적 수렴(Instrumental Convergence), `Reproducible Builds`, `SLSA Level 3`, `Sigstore Cosign`, `YubiKey` PGP 서명

---

## 저장소 구조 및 로컬 EPUB 빌드

```text
cuckoo-75-cents/
├── dist/                   # 최종 완결판 EPUB 3 전자책 (cuckoo-75-cents-v1.0.epub)
├── manuscript/             # 통합 마크다운 원고, 장별 원고(chapters/), EPUB CSS
├── publish/                # Velog 연재용 1~6화 파일, SEO 가이드, SNS 공유 초안
├── assets/                 # 전자책 표지, 인스타 4:5 표지, 1~6화 16:9 썸네일
└── scripts/                # 표지·썸네일 생성 Python 스크립트 및 Pandoc 빌드 스크립트
```

Pandoc이 설치되어 있다면 아래 명령으로 원고에서 EPUB 3 파일을 직접 다시 빌드할 수 있습니다.

```bash
./scripts/build_epub.sh
```
