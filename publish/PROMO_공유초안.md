# 《0.75달러의 뻐꾸기》 외부 백링크·커뮤니티 공유 초안 모음

- **1화 링크**: https://velog.io/@heavyuser73/hacking-novel-cuckoo-75-cents-ep01
- **시리즈 링크**: https://velog.io/@heavyuser73/series/0.75%EB%8B%AC%EB%9F%AC%EC%9D%98-%EB%BB%90%EA%BE%B8%EA%B8%B0-2026-%ED%98%84%EB%8C%80-%ED%95%B4%ED%82%B9-%EB%8B%A8%ED%8E%B8-%EC%86%8C%EC%84%A4

---

## 1. GeekNews (`Show GN`) 등록용 — https://news.hada.io/new

- **제목**: `Show GN: 2026년 실제 해킹 기술을 녹인 현대판 《뻐꾸기 알》 단편 소설 《0.75달러의 뻐꾸기》`
- **URL**: `https://velog.io/@heavyuser73/hacking-novel-cuckoo-75-cents-ep01`
- **본문 (선택 설명)**:
```text
클리퍼드 스톨의 고전 실화 《뻐꾸기 알(The Cuckoo's Egg)》과 영화 《스니커즈(Sneakers)》에서 영감을 받아, 2026년 현재의 실제 보안·인프라 기술을 엮어 쓴 현대 해킹 단편 소설(전 6화, 약 3만 자)의 1화를 공개합니다.

판교의 평범한 플랫폼 개발자가 망 분리된 AWS 프라이빗 스테이징 정산표에서 매월 17일 새벽 3시에 찍힌 '0.75달러(1,040원)'의 미세한 오차를 추적하면서 벌어지는 이야기입니다.

작품에 녹여낸 주요 기술 요소:
- AWS FinOps / VPC Flow Logs / eBPF(Tetragon) / tshark 패킷 추적
- XZ Utils(CVE-2024-3094) 스타일의 테스트 픽스처(.bin) 빌드 시점 링커 인젝션
- 양자내성암호(ML-KEM-768) DRBG 난수 편향 백도어(Kleptography / NOBUS)
- 북한 IT 위장 취업 조직·노트북 팜(KVM-over-IP), 중국 4차 수집(4th-party collection)
- Reproducible Builds / SLSA Level 3 / Sigstore Cosign 및 도구적 수렴을 일으킨 자율 AI 에이전트

가볍게 커피 한 잔 하시며 읽어보시고, 기술적 고증이나 전개에 대한 피드백 남겨주시면 감사하겠습니다! (2~6화는 순차 공개 예정이며 최종화에 무료 EPUB도 함께 공유할 예정입니다.)
```

---

## 2. OKKY (`사는얘기` / 커뮤니티) 공유용 — https://okky.kr

- **제목**: `[자작 단편] 야근하다 AWS 1,040원 오차 추적하는 현대 해킹 소설 써봤습니다 (0.75달러의 뻐꾸기)`
- **본문**:
```markdown
안녕하세요, 개발하면서 틈틈이 클리퍼드 스톨의 《뻐꾸기 알》과 영화 《스니커즈》 감성을 2026년 판교 개발자 버전으로 풀어낸 해킹 단편 소설을 하나 써봤습니다.

망 분리된 AWS 스테이징 환경에 매월 17일 새벽 3시마다 0.75달러(약 1,040원)가 찍혀 있는 걸 발견한 평범한 시니어 개발자가, "천 원짜리 때문에 야근하지 말라"는 주니어의 만류를 뿌리치고 eBPF와 패킷 로그를 뜯다가 판교 → 을지로 → 중국 선양 → 미국 버지니아로 번지는 음모에 휘말리는 이야기입니다.

만화 같은 해킹 대신 실제로 일어날 법한 최신 기술(`Tetragon eBPF`, `XZ Utils` 스타일 빌드 인젝션, `ML-KEM-768` 양자내성암호 백도어, `SLSA` 재현 빌드 등)과 개발자 현실 유머를 적절히 섞어봤습니다.

전 6화 완결 분량으로 준비했고 오늘 1화 먼저 공개했습니다. 점심시간이나 퇴근길에 가볍게 읽어보시고 피드백 주시면 감사하겠습니다!

👉 **1화 읽으러 가기 (Velog)**: https://velog.io/@heavyuser73/hacking-novel-cuckoo-75-cents-ep01
👉 **시리즈 전체 보기**: https://velog.io/@heavyuser73/series/0.75%EB%8B%AC%EB%9F%AC%EC%9D%98-%EB%BB%90%EA%BE%B8%EA%B8%B0-2026-%ED%98%84%EB%8C%80-%ED%95%B4%ED%82%B9-%EB%8B%A8%ED%8E%B8-%EC%86%8C%EC%84%A4
```

---

## 3. LinkedIn (링크드인) 공유용

```text
금요일 밤 10시 반 판교 사무실.
외부 인터넷을 완전히 끊어둔 AWS 스테이징 정산표에 매월 17일 새벽 3시마다 '0.75달러(1,040원)'가 청구되어 있다면, 그냥 넘어가실 건가요?

클리퍼드 스톨의 실화 《뻐꾸기 알》과 영화 《스니커즈》에서 영감을 얻어, 2026년 실제 사이버 보안 기술(eBPF, 양자내성암호 ML-KEM-768, XZ Utils 스타일 공급망 백도어, 노트북 팜, Reproducible Builds, 자율 AI 에이전트)을 바탕으로 현대 해킹 단편 소설 《0.75달러의 뻐꾸기》를 집필했습니다.

전 6화로 연재를 시작하며 오늘 1화를 공개합니다. 보안·인프라·AI에 관심 있는 분들께서 가볍게 즐겨주시면 좋겠습니다.

📖 1화 읽기: https://velog.io/@heavyuser73/hacking-novel-cuckoo-75-cents-ep01

#사이버보안 #해킹소설 #개발자 #AWS #eBPF #양자내성암호 #PQC #AI보안
```
