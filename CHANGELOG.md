# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

From 0.3.0 on, entries are written by release-please from the titles of the
merged pull requests (`feat` → Added, `fix` → Fixed). The open release PR holds
the next entry; edit it there before merging if a line needs rewording.

## [0.8.6](https://github.com/ForeactLabs/OpenExecutive/compare/v0.8.5...v0.8.6) (2026-12-13)


### Added

* **integrations:** post a department's updates in its Telegram topic ([#1268](https://github.com/ForeactLabs/OpenExecutive/issues/1268)) ([4af97f5](https://github.com/ForeactLabs/OpenExecutive/commit/4af97f5d5a986246aa0ea1f7bcd2a3bb4b5b955a))

## [0.8.5](https://github.com/ForeactLabs/OpenExecutive/compare/v0.8.4...v0.8.5) (2026-12-10)


### Fixed

* **integrations:** answer Telegram topic messages in their topic ([#1266](https://github.com/ForeactLabs/OpenExecutive/issues/1266)) ([c02b2df](https://github.com/ForeactLabs/OpenExecutive/commit/c02b2df57926d7808f29772740f8e97ae2a101e9))

## [0.8.4](https://github.com/ForeactLabs/OpenExecutive/compare/v0.8.3...v0.8.4) (2026-12-09)


### Added

* **briefing:** let people choose weekly summaries instead of daily ([#1264](https://github.com/ForeactLabs/OpenExecutive/issues/1264)) ([ade812a](https://github.com/ForeactLabs/OpenExecutive/commit/ade812a7d6bf60553f20bcd9d7a49abdf83e90f0))
* **browser:** set a slider, date or time field in one step ([#1223](https://github.com/ForeactLabs/OpenExecutive/issues/1223)) ([fffa724](https://github.com/ForeactLabs/OpenExecutive/commit/fffa724f74e971916c9e4502e6e49d4d0bcb061f))
* **memory:** make topic pages the way into what it knows ([#1227](https://github.com/ForeactLabs/OpenExecutive/issues/1227)) ([068558d](https://github.com/ForeactLabs/OpenExecutive/commit/068558dd15acec6615725640731cc4c0cf0bd3ca))
* **memory:** read project topic pages instead of keeping a separate projects list ([#1231](https://github.com/ForeactLabs/OpenExecutive/issues/1231)) ([96593eb](https://github.com/ForeactLabs/OpenExecutive/commit/96593ebb636ff09f80c24e538471732d6c6c92ca))
* **scheduler:** word every message outside a chat turn in one sender ([#1236](https://github.com/ForeactLabs/OpenExecutive/issues/1236)) ([a9d3048](https://github.com/ForeactLabs/OpenExecutive/commit/a9d304883c1572f34b79d245977eda04e35c1c1d))
* **ui:** spell out every card's choices as sentences ([#1243](https://github.com/ForeactLabs/OpenExecutive/issues/1243)) ([b4e6051](https://github.com/ForeactLabs/OpenExecutive/commit/b4e60511ab7d29a9b95c966f4630e5545b0d7927))


### Fixed

* **briefing:** send a missed week-ahead brief on the next morning ([#1265](https://github.com/ForeactLabs/OpenExecutive/issues/1265)) ([1485b87](https://github.com/ForeactLabs/OpenExecutive/commit/1485b87de6564410016355e46982ee1670edac69))
* **browser:** find a button the site drew again instead of failing the click ([#1233](https://github.com/ForeactLabs/OpenExecutive/issues/1233)) ([e40a2d8](https://github.com/ForeactLabs/OpenExecutive/commit/e40a2d8058cc6f728838a1b97cc7cf4757dd6325))
* **chat:** add moving dots and the time to the working line ([#1240](https://github.com/ForeactLabs/OpenExecutive/issues/1240)) ([6782ddc](https://github.com/ForeactLabs/OpenExecutive/commit/6782ddc11ca68dbf4b81de43d802b7bbf1f6c481))
* **chat:** catch a reply that says done over a step still on a card ([#1248](https://github.com/ForeactLabs/OpenExecutive/issues/1248)) ([fa66d91](https://github.com/ForeactLabs/OpenExecutive/commit/fa66d9158f86f3fedb83765c89eabaf3bb1057bd))
* **chat:** fill a new focus area from its chats in one go ([#1249](https://github.com/ForeactLabs/OpenExecutive/issues/1249)) ([6d6fa23](https://github.com/ForeactLabs/OpenExecutive/commit/6d6fa239b03816f29016afed30eb9e16992638d1))
* **chat:** keep a reply new when its asker left the chat mid-answer ([#1245](https://github.com/ForeactLabs/OpenExecutive/issues/1245)) ([fc985a7](https://github.com/ForeactLabs/OpenExecutive/commit/fc985a77d444660e49a9534ae1326a9f0299ba7f))
* **chat:** keep the first answer when a second look only rewords it ([#1237](https://github.com/ForeactLabs/OpenExecutive/issues/1237)) ([431cb01](https://github.com/ForeactLabs/OpenExecutive/commit/431cb013e7731b1adbd845ebabce5abf6b42c614))
* **chat:** name uploaded pictures for the Executive when words come with them ([#1257](https://github.com/ForeactLabs/OpenExecutive/issues/1257)) ([7cfc41e](https://github.com/ForeactLabs/OpenExecutive/commit/7cfc41e2d5443d30cd1b0d928113e6fbdb4617f3))
* **chat:** send pictures the person attaches to OpenRouter models ([#1263](https://github.com/ForeactLabs/OpenExecutive/issues/1263)) ([6a39d8f](https://github.com/ForeactLabs/OpenExecutive/commit/6a39d8f351a66940a644236f755fc5fdfcfe00f4))
* **chat:** show the working line as plain words for every kind of turn ([#1239](https://github.com/ForeactLabs/OpenExecutive/issues/1239)) ([517ebe6](https://github.com/ForeactLabs/OpenExecutive/commit/517ebe6dfe1ab8c869bca3e2caa0ba291036ab64))
* **delegation:** make follow-ups opt-in and send at most one per thread ([#1255](https://github.com/ForeactLabs/OpenExecutive/issues/1255)) ([aaf3273](https://github.com/ForeactLabs/OpenExecutive/commit/aaf32736e5c78bcbf5d8c0f6607c1e98188b2937))
* **knowledge:** stop delete_documents hiding store failures ([#1262](https://github.com/ForeactLabs/OpenExecutive/issues/1262)) ([f6fd0d9](https://github.com/ForeactLabs/OpenExecutive/commit/f6fd0d90aca34238773e7f2a5a1484dec0f0c6be))
* **memory:** drop the learned-this-week line above New since your last visit ([#1232](https://github.com/ForeactLabs/OpenExecutive/issues/1232)) ([e08e546](https://github.com/ForeactLabs/OpenExecutive/commit/e08e546d95ce429e90d7f0c11cce8addc846e97e))
* **memory:** forget what the person asks everywhere it was kept and find earlier answers again ([#1235](https://github.com/ForeactLabs/OpenExecutive/issues/1235)) ([d60e68b](https://github.com/ForeactLabs/OpenExecutive/commit/d60e68be5606326f0eee0e596ba6ecf68ef10fe0))
* **memory:** keep worked-out figures, answers, team rules and notes from every chat ([#1247](https://github.com/ForeactLabs/OpenExecutive/issues/1247)) ([0b931c4](https://github.com/ForeactLabs/OpenExecutive/commit/0b931c49394a37f4910ad979b8e09e458a74316a))
* **memory:** stop asking the owner to approve old facts ([#1242](https://github.com/ForeactLabs/OpenExecutive/issues/1242)) ([9164ba9](https://github.com/ForeactLabs/OpenExecutive/commit/9164ba942f5aa4974f083b1e882cb170b9f65d76))
* **memory:** work out a length counted from a weekday ([#1250](https://github.com/ForeactLabs/OpenExecutive/issues/1250)) ([2259977](https://github.com/ForeactLabs/OpenExecutive/commit/225997715ef6d935ac3dc6dba3a6b57b695911e3))
* **orchestrator:** build the own-words list at image build, not in a chat turn ([#1258](https://github.com/ForeactLabs/OpenExecutive/issues/1258)) ([dbcaf55](https://github.com/ForeactLabs/OpenExecutive/commit/dbcaf55323b19e06f2d1f20b976f4736a1d65c72))
* **orchestrator:** give every waiting step plain card words and fold repeat cards ([#1238](https://github.com/ForeactLabs/OpenExecutive/issues/1238)) ([2ff331b](https://github.com/ForeactLabs/OpenExecutive/commit/2ff331b3ff76212c577b1e1367feeeba837178f4))
* **scheduler:** let a chat follow-up read that chat's latest replies ([#1246](https://github.com/ForeactLabs/OpenExecutive/issues/1246)) ([1d22ab4](https://github.com/ForeactLabs/OpenExecutive/commit/1d22ab44641390f67e328edf268f43ea5c2de19d))
* **ui:** let a chat card's yes be pressed while the reply runs ([#1241](https://github.com/ForeactLabs/OpenExecutive/issues/1241)) ([e95064f](https://github.com/ForeactLabs/OpenExecutive/commit/e95064fa73dc5d734ae12ba6da8d994d7769d338))


### Changed

* **docker:** cap malloc arenas so the API gives memory back ([#1234](https://github.com/ForeactLabs/OpenExecutive/issues/1234)) ([b2409b0](https://github.com/ForeactLabs/OpenExecutive/commit/b2409b09b0ec17bd1048e47866b3213b8775652b))

## [0.8.3](https://github.com/ForeactLabs/OpenExecutive/compare/v0.8.2...v0.8.3) (2026-12-05)


### Added

* **artifacts:** share a document with a teammate ([#1208](https://github.com/ForeactLabs/OpenExecutive/issues/1208)) ([70fc5e0](https://github.com/ForeactLabs/OpenExecutive/commit/70fc5e0c13a6fb38301686cbbdcf776f7790ce0d))
* **browser:** leave a chat's hand-over in the background, open it on request ([#1183](https://github.com/ForeactLabs/OpenExecutive/issues/1183)) ([9255fea](https://github.com/ForeactLabs/OpenExecutive/commit/9255fead7149f1ce8e79c6d199432142ba195359))
* **browser:** let a follow-up someone set for themselves use their browser ([#1213](https://github.com/ForeactLabs/OpenExecutive/issues/1213)) ([48a6da8](https://github.com/ForeactLabs/OpenExecutive/commit/48a6da80e2b8a97b54ef1407f851625d8f150fa6))
* **browser:** let the sign-in form pick from a page's account list ([#1218](https://github.com/ForeactLabs/OpenExecutive/issues/1218)) ([aca7647](https://github.com/ForeactLabs/OpenExecutive/commit/aca76472957de0046e6f51acc8e66be3749381d6))
* **browser:** sign-in form for a hand-over in their own browser, email-first pages ([#1182](https://github.com/ForeactLabs/OpenExecutive/issues/1182)) ([3004749](https://github.com/ForeactLabs/OpenExecutive/commit/30047494c9192256dd0bcbd90f3c98e841d266e7))
* **chat:** cross out only a fact a second look corrected ([#1220](https://github.com/ForeactLabs/OpenExecutive/issues/1220)) ([7f2036c](https://github.com/ForeactLabs/OpenExecutive/commit/7f2036c67d45f97c923f8541f12d7fd674ee647c))
* **chat:** mark what a second look changed in a reply ([#1211](https://github.com/ForeactLabs/OpenExecutive/issues/1211)) ([8b34373](https://github.com/ForeactLabs/OpenExecutive/commit/8b34373c8b4180ac197bce5d80930c784411842f))
* **chat:** start work alongside a busy chat and list what is working now ([#1204](https://github.com/ForeactLabs/OpenExecutive/issues/1204)) ([13cdeb9](https://github.com/ForeactLabs/OpenExecutive/commit/13cdeb934d8f61117285f824253ddc05e0ce62cf))
* **memory:** check memory first with one recall step, matched by meaning ([#1216](https://github.com/ForeactLabs/OpenExecutive/issues/1216)) ([f6402cd](https://github.com/ForeactLabs/OpenExecutive/commit/f6402cde5c541f99087fb64aa5b9f93b32b73296))
* **memory:** keep and fix learned skills when looking back at a chat ([#1192](https://github.com/ForeactLabs/OpenExecutive/issues/1192)) ([20a3ec0](https://github.com/ForeactLabs/OpenExecutive/commit/20a3ec040536007df23a01183333df4699fed204))
* **memory:** keep how a website was used with a learned skill ([#1214](https://github.com/ForeactLabs/OpenExecutive/issues/1214)) ([b80cd50](https://github.com/ForeactLabs/OpenExecutive/commit/b80cd50ed455f4ed273d8f2fe09905bebd6609b2))
* **memory:** keep how the Executive did a job as a learned skill ([#1176](https://github.com/ForeactLabs/OpenExecutive/issues/1176)) ([a390361](https://github.com/ForeactLabs/OpenExecutive/commit/a390361ca693690299b566b32c5e0ef4dea00be9))
* **memory:** keep the workbench job that worked with its skill ([#1196](https://github.com/ForeactLabs/OpenExecutive/issues/1196)) ([7683d32](https://github.com/ForeactLabs/OpenExecutive/commit/7683d32fd7a4ecd9118634eb8e1e4c35f3b0d358))
* **memory:** keep topic pages of what is known and what was done ([#1219](https://github.com/ForeactLabs/OpenExecutive/issues/1219)) ([c36faa4](https://github.com/ForeactLabs/OpenExecutive/commit/c36faa4af9779206274b0321e60064eff42e6536))
* **memory:** set aside a learned skill that keeps leading to misses ([#1193](https://github.com/ForeactLabs/OpenExecutive/issues/1193)) ([cb15cef](https://github.com/ForeactLabs/OpenExecutive/commit/cb15cefd2cbd3cc2ed7388e74b1f739fa1120a3c))
* **providers:** offer Qwen, Kimi, GLM, MiniMax and Mistral models ([#1177](https://github.com/ForeactLabs/OpenExecutive/issues/1177)) ([c1b4678](https://github.com/ForeactLabs/OpenExecutive/commit/c1b46782b7590f11ba42da7fbde750936578e4ef))
* **scheduler:** let a deployment hear of follow-ups posted in a chat ([#1215](https://github.com/ForeactLabs/OpenExecutive/issues/1215)) ([d2d3f1a](https://github.com/ForeactLabs/OpenExecutive/commit/d2d3f1ac7f7ebc2298e3d9d6b3c61b96e46cf1fe))
* **texts:** make a waiting text's card work like an email draft ([#1170](https://github.com/ForeactLabs/OpenExecutive/issues/1170)) ([5ff4533](https://github.com/ForeactLabs/OpenExecutive/commit/5ff45331c28f9fc2d5dfaf4ebed093870c9e8ee5))
* **ui:** drop the Getting better numbers and Now gets right from Learning ([#1206](https://github.com/ForeactLabs/OpenExecutive/issues/1206)) ([178cd9a](https://github.com/ForeactLabs/OpenExecutive/commit/178cd9ac74d06e4982b1f37282835a20ea48169f))
* **ui:** fold the Memory page's lists to one line each ([#1190](https://github.com/ForeactLabs/OpenExecutive/issues/1190)) ([0629465](https://github.com/ForeactLabs/OpenExecutive/commit/06294656f2313fd29f702d4af035fbdd07dbdd45))
* **ui:** pulse the working mark the way a voice does while it talks ([#1209](https://github.com/ForeactLabs/OpenExecutive/issues/1209)) ([470c94d](https://github.com/ForeactLabs/OpenExecutive/commit/470c94df481c739a6b1b7b21a8f29d3b1192248e))
* **ui:** ripple the working mark's seats round the ring ([#1210](https://github.com/ForeactLabs/OpenExecutive/issues/1210)) ([1e102f8](https://github.com/ForeactLabs/OpenExecutive/commit/1e102f80613f6c0317ff7b1bb020e42ebd289b9c))
* **ui:** show the work folder as a tab of Documents ([#1189](https://github.com/ForeactLabs/OpenExecutive/issues/1189)) ([0265348](https://github.com/ForeactLabs/OpenExecutive/commit/02653483f38e6b5925ab6130d0d1100232bce4fc))
* **workflows:** run Python jobs in workflows and background work, with a work folder ([#1180](https://github.com/ForeactLabs/OpenExecutive/issues/1180)) ([1f246d1](https://github.com/ForeactLabs/OpenExecutive/commit/1f246d100adf81257cc4b34b62edc7bd8f184789))


### Fixed

* **alerts:** keep a workflow's repeated message on one card ([#1178](https://github.com/ForeactLabs/OpenExecutive/issues/1178)) ([d9e0d5c](https://github.com/ForeactLabs/OpenExecutive/commit/d9e0d5c3cef7317146924dc307813a05adf17b0a))
* **approvals:** keep a card whose step went nowhere and let text-me reach the person ([#1201](https://github.com/ForeactLabs/OpenExecutive/issues/1201)) ([3f05dd2](https://github.com/ForeactLabs/OpenExecutive/commit/3f05dd2f34a98a4c833cac8ba59c2b3d27056aff))
* **briefing:** ask about a past-due note once, as a question to the reader ([#1179](https://github.com/ForeactLabs/OpenExecutive/issues/1179)) ([faee312](https://github.com/ForeactLabs/OpenExecutive/commit/faee312b03feb60ee996211037f57edaa3b15b13))
* **briefing:** rest a turned-down kind for a week and keep two kinds on offer ([#1181](https://github.com/ForeactLabs/OpenExecutive/issues/1181)) ([3e3e52a](https://github.com/ForeactLabs/OpenExecutive/commit/3e3e52a5176faeb26f24279c34d669f8d0ec7cfc))
* **briefing:** run the take-on pass again when it got no list back ([#1199](https://github.com/ForeactLabs/OpenExecutive/issues/1199)) ([30b7abd](https://github.com/ForeactLabs/OpenExecutive/commit/30b7abd51f2a2e62b41f0e3bdcad0d7991366989))
* **briefing:** stop building the Home header nobody sees ([#1188](https://github.com/ForeactLabs/OpenExecutive/issues/1188)) ([225c3bb](https://github.com/ForeactLabs/OpenExecutive/commit/225c3bbb821d3ada0d1bfd96375d23532cf59392))
* **browser:** close the tabs a workflow run or chat opened once it is done ([#1187](https://github.com/ForeactLabs/OpenExecutive/issues/1187)) ([fb5b0e2](https://github.com/ForeactLabs/OpenExecutive/commit/fb5b0e209da923ff734e6f33531464780d7c93fc))
* **browser:** read and sign in on boxes inside a page's embedded frames ([#1191](https://github.com/ForeactLabs/OpenExecutive/issues/1191)) ([db1ed72](https://github.com/ForeactLabs/OpenExecutive/commit/db1ed727721a6a359ed3b67c6f36d9fc409a2fc2))
* **browser:** read pages with SVG icons, which failed every look ([#1205](https://github.com/ForeactLabs/OpenExecutive/issues/1205)) ([3ff9e0a](https://github.com/ForeactLabs/OpenExecutive/commit/3ff9e0ace7d2866d8f9b49a0913410fbab609ef6))
* **chat:** keep the answer on screen until its rewrite starts ([#1184](https://github.com/ForeactLabs/OpenExecutive/issues/1184)) ([8f95d89](https://github.com/ForeactLabs/OpenExecutive/commit/8f95d8907f7d946efa03aa32f5a999248b83a7d2))
* **extension:** find sign-in boxes inside page components ([#1174](https://github.com/ForeactLabs/OpenExecutive/issues/1174)) ([798a6e0](https://github.com/ForeactLabs/OpenExecutive/commit/798a6e0df4ed73a833f594bafefac4380b6ca7ad))
* **integrations:** don't answer people who aren't on the team in chats and texts ([#1207](https://github.com/ForeactLabs/OpenExecutive/issues/1207)) ([e622400](https://github.com/ForeactLabs/OpenExecutive/commit/e6224006f4a5b91752d500afcbf7ac03785357eb))
* **memory:** hide only the parts of a topic page that came from mail ([#1224](https://github.com/ForeactLabs/OpenExecutive/issues/1224)) ([e424d94](https://github.com/ForeactLabs/OpenExecutive/commit/e424d944744945ac0e021c28f222ef30c1f07ab6))
* **memory:** keep a learned skill by default after a finished multi-step job ([#1217](https://github.com/ForeactLabs/OpenExecutive/issues/1217)) ([ba8a572](https://github.com/ForeactLabs/OpenExecutive/commit/ba8a5726ab777c794fc0209d956fc4400cf39d66))
* **memory:** keep a skill's website part and update the skill when a job is done again ([#1222](https://github.com/ForeactLabs/OpenExecutive/issues/1222)) ([c987419](https://github.com/ForeactLabs/OpenExecutive/commit/c9874195e3ae5551fa9a9dffd3d76f7fa1176780))
* **memory:** keep an initiative from someone's own chat to them until they share it ([#1145](https://github.com/ForeactLabs/OpenExecutive/issues/1145)) ([0f2a408](https://github.com/ForeactLabs/OpenExecutive/commit/0f2a40881f650ab2d407de108d485cb2ec0665ab))
* **orchestrator:** check claims of calls and earlier work, and the retry ([#1200](https://github.com/ForeactLabs/OpenExecutive/issues/1200)) ([76f2c8f](https://github.com/ForeactLabs/OpenExecutive/commit/76f2c8f7905a8f192e27ef8b9db9ca55f6297580))
* **orchestrator:** check every short read and name what a held browser click acts on ([#1212](https://github.com/ForeactLabs/OpenExecutive/issues/1212)) ([2e9d33f](https://github.com/ForeactLabs/OpenExecutive/commit/2e9d33fe21986cf8fec2252b71d029803f758be8))
* **orchestrator:** check how-to notes and the look-back's replies as our own words ([#1226](https://github.com/ForeactLabs/OpenExecutive/issues/1226)) ([d4ae0e6](https://github.com/ForeactLabs/OpenExecutive/commit/d4ae0e6088f06bbb0c8d4dafe80997ac34b0bc49))
* **orchestrator:** keep pressing a picker without ending the turn ([#1221](https://github.com/ForeactLabs/OpenExecutive/issues/1221)) ([0bafb79](https://github.com/ForeactLabs/OpenExecutive/commit/0bafb79ca70547978f09937caece0494a84c33d2))
* **orchestrator:** let a plain Approve on an In training card allow its kind ([#1195](https://github.com/ForeactLabs/OpenExecutive/issues/1195)) ([5cf494e](https://github.com/ForeactLabs/OpenExecutive/commit/5cf494e329b6a3a3e88c57848108402556895d71))
* **orchestrator:** let anyone on the team look up briefing items wherever they ask ([#1194](https://github.com/ForeactLabs/OpenExecutive/issues/1194)) ([ac731e3](https://github.com/ForeactLabs/OpenExecutive/commit/ac731e3ac9df4c7e6efcaf58ad890d746c9a49b5))
* **persona:** keep to everyday words, never the system's ([#1172](https://github.com/ForeactLabs/OpenExecutive/issues/1172)) ([aa40554](https://github.com/ForeactLabs/OpenExecutive/commit/aa405548135759290135bfe3c4e2093e6171772a))
* **scheduler:** keep hourly follow-ups going and answer in the chat they came from ([#1203](https://github.com/ForeactLabs/OpenExecutive/issues/1203)) ([927e720](https://github.com/ForeactLabs/OpenExecutive/commit/927e72057f5480621e97ff15032e90eff5571b66))
* **ui:** open the Tasks page on Mine ([#1202](https://github.com/ForeactLabs/OpenExecutive/issues/1202)) ([f70bf05](https://github.com/ForeactLabs/OpenExecutive/commit/f70bf0526be80d1f06849c9802b23806b74c6706))
* **ui:** put dictated words in the box as soon as the mic stops ([#1185](https://github.com/ForeactLabs/OpenExecutive/issues/1185)) ([e3d3766](https://github.com/ForeactLabs/OpenExecutive/commit/e3d376634f7c382255abb0dd78b4c2354a262bca))
* **ui:** say Open Executive uses AI under the chat box ([#1225](https://github.com/ForeactLabs/OpenExecutive/issues/1225)) ([e2e3bf1](https://github.com/ForeactLabs/OpenExecutive/commit/e2e3bf1ba4eea7f6567c6b403ae117fc68496ba1))
* **workflows:** show the principal their own brief on the Documents page ([#1175](https://github.com/ForeactLabs/OpenExecutive/issues/1175)) ([751aff4](https://github.com/ForeactLabs/OpenExecutive/commit/751aff493ca7b268edeeb36b3cfdd6e247be95ae))
* **workflows:** stop calling an alert the last look already flagged new ([#1198](https://github.com/ForeactLabs/OpenExecutive/issues/1198)) ([63de43a](https://github.com/ForeactLabs/OpenExecutive/commit/63de43af183d0085b7a97b5de4ec512de130869c))

## [0.8.2](https://github.com/ForeactLabs/OpenExecutive/compare/v0.8.1...v0.8.2) (2026-12-03)


### Added

* **alerts:** cards say what they are for, clear once read and carry on in their chat ([#1118](https://github.com/ForeactLabs/OpenExecutive/issues/1118)) ([6b56203](https://github.com/ForeactLabs/OpenExecutive/commit/6b56203f8d302e18ba651d2712cbee6baa3dc825))
* **alerts:** say why a card is there and clear a document card once opened ([#1114](https://github.com/ForeactLabs/OpenExecutive/issues/1114)) ([318beac](https://github.com/ForeactLabs/OpenExecutive/commit/318beacc312d61669aa3eddb5de397d3d8794626))
* **alerts:** title a card about what came in with one line on who and what ([#1119](https://github.com/ForeactLabs/OpenExecutive/issues/1119)) ([5b0c2a1](https://github.com/ForeactLabs/OpenExecutive/commit/5b0c2a1f6877cc99180f6eb59a5dfe36914b4b46))
* **browser:** list a page's sign-in fields and connect by Chrome policy again ([#1102](https://github.com/ForeactLabs/OpenExecutive/issues/1102)) ([b47de38](https://github.com/ForeactLabs/OpenExecutive/commit/b47de386d51fc3d75ec7428f86e0fa33d2a47111))
* **chat:** add focus areas that keep notes, documents and people for their chats ([#1098](https://github.com/ForeactLabs/OpenExecutive/issues/1098)) ([abaa3e7](https://github.com/ForeactLabs/OpenExecutive/commit/abaa3e7056ef212e2251bdee1396d1b5263905ba))
* **chat:** let the Executive make and tidy focus areas ([#1157](https://github.com/ForeactLabs/OpenExecutive/issues/1157)) ([5410043](https://github.com/ForeactLabs/OpenExecutive/commit/5410043c588ba4e978866adbc6e8ed0710034832))
* **chat:** let the Executive read a web page on any model ([#1161](https://github.com/ForeactLabs/OpenExecutive/issues/1161)) ([a9031ce](https://github.com/ForeactLabs/OpenExecutive/commit/a9031ce632980e1b605bb8c26c43336ce39fd0a2))
* **chat:** offer to make a busy topic a focus area ([#1169](https://github.com/ForeactLabs/OpenExecutive/issues/1169)) ([d267115](https://github.com/ForeactLabs/OpenExecutive/commit/d267115041babc70c01198fdba078524e87ec11a))
* **chat:** say what works when something is out of reach ([#1105](https://github.com/ForeactLabs/OpenExecutive/issues/1105)) ([a391529](https://github.com/ForeactLabs/OpenExecutive/commit/a391529dd72e055808e01f54d6e2eeea879f5230))
* **chat:** show Gmail, Outlook and app logos on timeline steps ([#1168](https://github.com/ForeactLabs/OpenExecutive/issues/1168)) ([864455d](https://github.com/ForeactLabs/OpenExecutive/commit/864455d7dd8994b4c51dc3d885f83e91a442f37b))
* **knowledge:** say who added each company document and keep earlier copies ([#1130](https://github.com/ForeactLabs/OpenExecutive/issues/1130)) ([a506a15](https://github.com/ForeactLabs/OpenExecutive/commit/a506a154c7c63d4c0253d651be1e56f44a6a545f))
* **memory:** link what memory holds about a person or company ([#1123](https://github.com/ForeactLabs/OpenExecutive/issues/1123)) ([7222a83](https://github.com/ForeactLabs/OpenExecutive/commit/7222a838ea15cb630f0a924add9834f8910f172d))
* **orchestrator:** let chat() take what the person sends while it works ([#1133](https://github.com/ForeactLabs/OpenExecutive/issues/1133)) ([e02cbbb](https://github.com/ForeactLabs/OpenExecutive/commit/e02cbbb627b7b95b0fdd6a49056ff5804083bda2))
* **orchestrator:** let follow-ups a team person set read connected apps ([#1113](https://github.com/ForeactLabs/OpenExecutive/issues/1113)) ([26a3630](https://github.com/ForeactLabs/OpenExecutive/commit/26a3630f625a8eab2a28a71f543d83bc57b9f12c))
* **orchestrator:** let unattended runs think at a set effort ([#1101](https://github.com/ForeactLabs/OpenExecutive/issues/1101)) ([18441a2](https://github.com/ForeactLabs/OpenExecutive/commit/18441a2ba2d33316446f73d6eb3807c138b185e4))
* **ui:** fold long sent messages in chat behind Show all ([#1149](https://github.com/ForeactLabs/OpenExecutive/issues/1149)) ([96a3666](https://github.com/ForeactLabs/OpenExecutive/commit/96a3666062ba413dc53e02ff9c69a46e36d7a7f0))
* **ui:** say under the chat box that Open Executive is an AI and can make mistakes ([#1153](https://github.com/ForeactLabs/OpenExecutive/issues/1153)) ([21d2356](https://github.com/ForeactLabs/OpenExecutive/commit/21d2356916af5796fe6697d1c6c6a9ce912116ad))
* **workflows:** let a Python job name the sites it needs, through Approvals ([#1148](https://github.com/ForeactLabs/OpenExecutive/issues/1148)) ([38b9b43](https://github.com/ForeactLabs/OpenExecutive/commit/38b9b43a7510367850a1b085ecf90bfdf34fdc0c))
* **workflows:** let long Python jobs finish in the background and post into the chat ([#1141](https://github.com/ForeactLabs/OpenExecutive/issues/1141)) ([d6133cd](https://github.com/ForeactLabs/OpenExecutive/commit/d6133cdbd8572b29ab113b6b53409356b6ede7b2))
* **workflows:** name a job runner's command-line tools in the job tool ([#1124](https://github.com/ForeactLabs/OpenExecutive/issues/1124)) ([343815f](https://github.com/ForeactLabs/OpenExecutive/commit/343815f8fb2c29bb4c54049953eb015448d7f28d))
* **workflows:** receive runner job result files up to 200 MB straight to disk ([#1132](https://github.com/ForeactLabs/OpenExecutive/issues/1132)) ([f2d4cf3](https://github.com/ForeactLabs/OpenExecutive/commit/f2d4cf3859d935c11ec8ebd0a00a0fcd6c5fd88e))


### Fixed

* **alerts:** name held steps in plain words ([#1099](https://github.com/ForeactLabs/OpenExecutive/issues/1099)) ([6ea60d6](https://github.com/ForeactLabs/OpenExecutive/commit/6ea60d628959c551bf4418a52beee5dfe5880a0f))
* **alerts:** open a card's email link where it is answered ([#1125](https://github.com/ForeactLabs/OpenExecutive/issues/1125)) ([cdfaeaf](https://github.com/ForeactLabs/OpenExecutive/commit/cdfaeafd85bab588df82aae8295d31d527d78534))
* **approvals:** keep a teammate's step that reaches outside the team on their card ([#1164](https://github.com/ForeactLabs/OpenExecutive/issues/1164)) ([e9df3ae](https://github.com/ForeactLabs/OpenExecutive/commit/e9df3ae18d3f0c8c3f644a1063cd1bbd3fee1ed4))
* **approvals:** show steps held In training or by Your rules as one card in the chat ([#1167](https://github.com/ForeactLabs/OpenExecutive/issues/1167)) ([cc23518](https://github.com/ForeactLabs/OpenExecutive/commit/cc23518164ebfa106d748a20530711f23ec85ce3))
* **briefing:** keep closed and teammates' cards out of the brief and tell chat lines once ([#1156](https://github.com/ForeactLabs/OpenExecutive/issues/1156)) ([7be1d6e](https://github.com/ForeactLabs/OpenExecutive/commit/7be1d6e835feff3a25bcadd901dd6953c39f321d))
* **briefing:** keep one person's news out from under another's name in Right now ([#1165](https://github.com/ForeactLabs/OpenExecutive/issues/1165)) ([7dd8439](https://github.com/ForeactLabs/OpenExecutive/commit/7dd8439380066bbd8c368844162204f1f2675940))
* **briefing:** stop Right now inventing deadlines from NOW and say what a held step is ([#1140](https://github.com/ForeactLabs/OpenExecutive/issues/1140)) ([bddb515](https://github.com/ForeactLabs/OpenExecutive/commit/bddb5159c80bb56c8360a97b489eaad40b81f929))
* **browser:** click the control inside a page's components ([#1110](https://github.com/ForeactLabs/OpenExecutive/issues/1110)) ([383c85a](https://github.com/ForeactLabs/OpenExecutive/commit/383c85af740a6018b4d2780d47a293499b973fab))
* **browser:** remove the extension's Stop bar ([#1155](https://github.com/ForeactLabs/OpenExecutive/issues/1155)) ([e097c43](https://github.com/ForeactLabs/OpenExecutive/commit/e097c437232b5b3a017b3aadbb54533af9149a86))
* **chat:** back a promise to do it later and always answer a long job ([#1160](https://github.com/ForeactLabs/OpenExecutive/issues/1160)) ([cf37333](https://github.com/ForeactLabs/OpenExecutive/commit/cf373335b7268a6e19f9729872e64c07118fe577))
* **chat:** keep a moved chat in its focus area ([#1115](https://github.com/ForeactLabs/OpenExecutive/issues/1115)) ([0cd7912](https://github.com/ForeactLabs/OpenExecutive/commit/0cd791277f8721f2ef2bfbbc5daa7b675771bacb))
* **chat:** keep the message and say so when a turn fails ([#1111](https://github.com/ForeactLabs/OpenExecutive/issues/1111)) ([0ed85df](https://github.com/ForeactLabs/OpenExecutive/commit/0ed85df274d6b9c4120c774a9142a0b99d59142e))
* **chat:** keep the person's message when a restart cuts a reply off ([#1107](https://github.com/ForeactLabs/OpenExecutive/issues/1107)) ([cdadb99](https://github.com/ForeactLabs/OpenExecutive/commit/cdadb998a1ec092095af5ed9b330a18969845b64))
* **chat:** leave out thinking signed over a dropped look or screenshot ([#1108](https://github.com/ForeactLabs/OpenExecutive/issues/1108)) ([6d3a341](https://github.com/ForeactLabs/OpenExecutive/commit/6d3a3419a61a7941856eb05d26b1c95c95a18654))
* **chat:** reuse an earlier chat's files and keep line breaks in replies ([#1106](https://github.com/ForeactLabs/OpenExecutive/issues/1106)) ([fd868b5](https://github.com/ForeactLabs/OpenExecutive/commit/fd868b57fa8e3fdf4bcf5447aa073d4a6934d062))
* **chat:** stop offering to move a chat into a new one ([#1109](https://github.com/ForeactLabs/OpenExecutive/issues/1109)) ([9943ed7](https://github.com/ForeactLabs/OpenExecutive/commit/9943ed751be40de2369cd28fb7f12a1a864c697c))
* **delegation:** count chat emails sent before sent_at was kept ([#1134](https://github.com/ForeactLabs/OpenExecutive/issues/1134)) ([be4e751](https://github.com/ForeactLabs/OpenExecutive/commit/be4e7518f00a8c8a025c110626066ee71e3af570))
* **delegation:** show texts that came in after a held reply as Since then ([#1150](https://github.com/ForeactLabs/OpenExecutive/issues/1150)) ([4070275](https://github.com/ForeactLabs/OpenExecutive/commit/4070275247e44e482748fb4023132a542b084a91))
* **delegation:** show what they wrote on a text reply's card ([#1135](https://github.com/ForeactLabs/OpenExecutive/issues/1135)) ([a443280](https://github.com/ForeactLabs/OpenExecutive/commit/a4432802a9d04fc909852c5b6cde85e6e2b87824))
* **deps:** bump ws to 8.23.1 in docker/pysandbox ([#1112](https://github.com/ForeactLabs/OpenExecutive/issues/1112)) ([c25060f](https://github.com/ForeactLabs/OpenExecutive/commit/c25060f6d1ee8635007d07ce8f05642cec303f34))
* **memory:** link a note whose counterpart has a description in brackets ([#1129](https://github.com/ForeactLabs/OpenExecutive/issues/1129)) ([ce18fe8](https://github.com/ForeactLabs/OpenExecutive/commit/ce18fe88c37e80c2158a82268e86baa966baff59))
* **orchestrator:** add a Waits rule asked for in chat right away ([#1139](https://github.com/ForeactLabs/OpenExecutive/issues/1139)) ([e525217](https://github.com/ForeactLabs/OpenExecutive/commit/e5252171bcb021f1894fe999a3d454f1e7fef5f4))
* **orchestrator:** keep only the newest page look in a turn's reading ([#1095](https://github.com/ForeactLabs/OpenExecutive/issues/1095)) ([bcbd717](https://github.com/ForeactLabs/OpenExecutive/commit/bcbd7179eab35cb16f361b5f4e852d8465a4ced1))
* **orchestrator:** keep who a teammate's card is private to, and answer who is asking in one place ([#1146](https://github.com/ForeactLabs/OpenExecutive/issues/1146)) ([65f0277](https://github.com/ForeactLabs/OpenExecutive/commit/65f0277a0979312fa75fb6c171e6bfeccb50dce1))
* **orchestrator:** leave the Executive's own words out of the content check ([#1117](https://github.com/ForeactLabs/OpenExecutive/issues/1117)) ([e9594ec](https://github.com/ForeactLabs/OpenExecutive/commit/e9594ec7472fa1551dd9c26b4e958ecc6df57409))
* **orchestrator:** let a connected app's look-up carry on after any read ([#1126](https://github.com/ForeactLabs/OpenExecutive/issues/1126)) ([ea73f51](https://github.com/ForeactLabs/OpenExecutive/commit/ea73f51e6a6ffc63e70c8c32a1701b1f1d0d2d64))
* **orchestrator:** let a held note wait on a card ([#1136](https://github.com/ForeactLabs/OpenExecutive/issues/1136)) ([01378dc](https://github.com/ForeactLabs/OpenExecutive/commit/01378dca6e6462953e93b227d3118809026c0731))
* **orchestrator:** let a step that only looks carry on after any read ([#1121](https://github.com/ForeactLabs/OpenExecutive/issues/1121)) ([7395ea5](https://github.com/ForeactLabs/OpenExecutive/commit/7395ea55257929fd98f6cc5dbb047b95db12e8f8))
* **orchestrator:** say a stranger's step came from their message ([#1166](https://github.com/ForeactLabs/OpenExecutive/issues/1166)) ([24acd26](https://github.com/ForeactLabs/OpenExecutive/commit/24acd26f685e0278746321a34019ee1adb6fbb44))
* **orchestrator:** say what a held follow-up is about and when ([#1103](https://github.com/ForeactLabs/OpenExecutive/issues/1103)) ([0db7e76](https://github.com/ForeactLabs/OpenExecutive/commit/0db7e7620d9004eb9363dd76f2c70fd8e3f1110e))
* **research:** ground vendor findings only in vendors the company names ([#1138](https://github.com/ForeactLabs/OpenExecutive/issues/1138)) ([96ff6c7](https://github.com/ForeactLabs/OpenExecutive/commit/96ff6c7eef12a2e5461e1ef7211eede50fc97c9f))
* **scheduler:** book a repeating check as one follow-up with an end and send its result once ([#1154](https://github.com/ForeactLabs/OpenExecutive/issues/1154)) ([e05cb8c](https://github.com/ForeactLabs/OpenExecutive/commit/e05cb8cb7bec012ad20ad8a02c06fc916a8a8d10))
* take replies on a card read away and keep the browser relay after an update ([#1162](https://github.com/ForeactLabs/OpenExecutive/issues/1162)) ([10c41b8](https://github.com/ForeactLabs/OpenExecutive/commit/10c41b8fb402281cdcd91d05add13fb409ebc1fc))
* **texts:** point to the Texts page when texts are off ([#1120](https://github.com/ForeactLabs/OpenExecutive/issues/1120)) ([c63b5f4](https://github.com/ForeactLabs/OpenExecutive/commit/c63b5f43ac6d430c785422593ae943259c5328ae))
* **texts:** send the reply to a texter on People at the Approvals level ([#1159](https://github.com/ForeactLabs/OpenExecutive/issues/1159)) ([288cdab](https://github.com/ForeactLabs/OpenExecutive/commit/288cdabf0e24f4dc9d85b9ee3fc212f4f7b565ca))
* **today:** say what Done for you rows did and for whom ([#1128](https://github.com/ForeactLabs/OpenExecutive/issues/1128)) ([9501693](https://github.com/ForeactLabs/OpenExecutive/commit/95016939ba514f1a39a7c4f34a339625bcf35d5e))
* **ui:** keep a read-on-open card in place while it is open ([#1158](https://github.com/ForeactLabs/OpenExecutive/issues/1158)) ([ed1cad0](https://github.com/ForeactLabs/OpenExecutive/commit/ed1cad0c2b6657f128bd6f556fb73555ab8c45ff))
* **ui:** say the step's own verb or Do it on a card's yes, and Skip on its no ([#1144](https://github.com/ForeactLabs/OpenExecutive/issues/1144)) ([a2de6b2](https://github.com/ForeactLabs/OpenExecutive/commit/a2de6b27a44733945a9e8fbef4834f9e6a29595e))
* **ui:** say when a connected source is behind its sync schedule ([#1104](https://github.com/ForeactLabs/OpenExecutive/issues/1104)) ([f8e388e](https://github.com/ForeactLabs/OpenExecutive/commit/f8e388eee4fbce19bffc1f578ca01265621241b7))
* **ui:** show a held step's card before the reply has words ([#1143](https://github.com/ForeactLabs/OpenExecutive/issues/1143)) ([cacc890](https://github.com/ForeactLabs/OpenExecutive/commit/cacc890ab91c02bc84ceee3c56a00b6ed3151b66))


### Changed

* **ui:** stop status checks on hidden tabs and share them across tabs ([#1094](https://github.com/ForeactLabs/OpenExecutive/issues/1094)) ([101176d](https://github.com/ForeactLabs/OpenExecutive/commit/101176d3c97d03e71862be4a317c2839a8746ab6))

## [0.8.1](https://github.com/ForeactLabs/OpenExecutive/compare/v0.8.0...v0.8.1) (2026-12-01)


### Added

* **alerts:** talk with the Executive on a card ([#1052](https://github.com/ForeactLabs/OpenExecutive/issues/1052)) ([ad834c3](https://github.com/ForeactLabs/OpenExecutive/commit/ad834c364ebbf852cf82cc36bf10a3e03d945e26))
* **briefing:** learn from a person's own mail once, when they connect it ([#1041](https://github.com/ForeactLabs/OpenExecutive/issues/1041)) ([b03891d](https://github.com/ForeactLabs/OpenExecutive/commit/b03891dc2edc0634eba6fcb6fcd7ad9c7394caba))
* **briefing:** retell only what moved and send teammates a brief ([#1015](https://github.com/ForeactLabs/OpenExecutive/issues/1015)) ([375275b](https://github.com/ForeactLabs/OpenExecutive/commit/375275b3374a25e61092f99696a0c34192f8965f))
* **briefing:** stack texts and email replies in For you by kind ([#1049](https://github.com/ForeactLabs/OpenExecutive/issues/1049)) ([a8c055e](https://github.com/ForeactLabs/OpenExecutive/commit/a8c055ee11498ba197ec1097fe241ee918ce1a7d))
* **browser:** connect the extension to a site set by Chrome policy ([#1027](https://github.com/ForeactLabs/OpenExecutive/issues/1027)) ([27d41f8](https://github.com/ForeactLabs/OpenExecutive/commit/27d41f846406284a6bf21882873bde83af201d5c))
* **browser:** keep a look's screenshot as a file the Executive can attach ([#1045](https://github.com/ForeactLabs/OpenExecutive/issues/1045)) ([7f82887](https://github.com/ForeactLabs/OpenExecutive/commit/7f8288728580beefd98b0971f7ccea21e23fc6c9))
* **chat:** drop or paste files into chat and send a picture on its own ([#1071](https://github.com/ForeactLabs/OpenExecutive/issues/1071)) ([b025a8e](https://github.com/ForeactLabs/OpenExecutive/commit/b025a8e2d373609e0bdc46242de97c5e01902a6d))
* **chat:** move a chat that changed topic into a new chat ([#1075](https://github.com/ForeactLabs/OpenExecutive/issues/1075)) ([edebb75](https://github.com/ForeactLabs/OpenExecutive/commit/edebb752e223868cbdff1aa37340113333462ae2))
* **chat:** show a connected app's name and icon on its steps ([#1073](https://github.com/ForeactLabs/OpenExecutive/issues/1073)) ([8f41250](https://github.com/ForeactLabs/OpenExecutive/commit/8f41250b07e0042976c64a62c2af43f97653109f))
* **chat:** show what a turn did as a tappable timeline ([#1008](https://github.com/ForeactLabs/OpenExecutive/issues/1008)) ([48a4c99](https://github.com/ForeactLabs/OpenExecutive/commit/48a4c99d8b9543b5457664bae0d1aabf76c927f0))
* **chat:** show what each timeline step touched, with a site's own icon ([#1026](https://github.com/ForeactLabs/OpenExecutive/issues/1026)) ([1114f7f](https://github.com/ForeactLabs/OpenExecutive/commit/1114f7ffe4b5f5bcc9a4b159b2bea0ea66138b67))
* **chat:** show which chats have new replies ([#1081](https://github.com/ForeactLabs/OpenExecutive/issues/1081)) ([8cc8ac2](https://github.com/ForeactLabs/OpenExecutive/commit/8cc8ac28d6467dc64fce0ac1698da5d47a4284d4))
* **delegation:** keep what reaches a person's inbox as Executive context ([#1007](https://github.com/ForeactLabs/OpenExecutive/issues/1007)) ([25dbe34](https://github.com/ForeactLabs/OpenExecutive/commit/25dbe34c90f16c0f927dbd529fd1c0800fab3795))
* **monitoring:** show watch finds by how close they are to the company ([#1020](https://github.com/ForeactLabs/OpenExecutive/issues/1020)) ([39db36e](https://github.com/ForeactLabs/OpenExecutive/commit/39db36ed54c8791ed90190c303e2a5165a53a256))
* **people:** add contact keeper hooks for people the principal called or told the Executive about ([#1053](https://github.com/ForeactLabs/OpenExecutive/issues/1053)) ([d69b536](https://github.com/ForeactLabs/OpenExecutive/commit/d69b5367edaa5f4366245f1d5f0202e3081d04c3))
* **people:** delete a wrong entry or merge it into the right person ([#1074](https://github.com/ForeactLabs/OpenExecutive/issues/1074)) ([205203b](https://github.com/ForeactLabs/OpenExecutive/commit/205203bd8bc353f8a2fb49177ad35206d61314f8))
* **people:** edit each line of a person's card in place, with relationship and company ([#1058](https://github.com/ForeactLabs/OpenExecutive/issues/1058)) ([7edd75d](https://github.com/ForeactLabs/OpenExecutive/commit/7edd75d471138be6899a454430bc655be960adfb))
* **ui:** add the chat mic to the Home ask box ([#1016](https://github.com/ForeactLabs/OpenExecutive/issues/1016)) ([805cf80](https://github.com/ForeactLabs/OpenExecutive/commit/805cf806d8a33c87f86ad193d088ae1758c93865))
* **ui:** book a text for later from the Texts page ([#1043](https://github.com/ForeactLabs/OpenExecutive/issues/1043)) ([1dfb1b4](https://github.com/ForeactLabs/OpenExecutive/commit/1dfb1b46700c69f9ff34ba534baab951aaad1df6))
* **ui:** call Home's I could also section Ideas ([#1068](https://github.com/ForeactLabs/OpenExecutive/issues/1068)) ([6ca55e9](https://github.com/ForeactLabs/OpenExecutive/commit/6ca55e9761bd422c8843b4381172543163ff77f9))
* **ui:** draw the chat working mark in purple and mark Home's sections ([#1009](https://github.com/ForeactLabs/OpenExecutive/issues/1009)) ([3c11079](https://github.com/ForeactLabs/OpenExecutive/commit/3c1107952c781271bef1c5b2234ee4ebe60c5e96))
* **ui:** group the main menu into sections and add a Texts page ([#1024](https://github.com/ForeactLabs/OpenExecutive/issues/1024)) ([11f3718](https://github.com/ForeactLabs/OpenExecutive/commit/11f371824f03ecf4febb37fb60b40ff48d17cd82))
* **ui:** group the Texts page by what needs you ([#1032](https://github.com/ForeactLabs/OpenExecutive/issues/1032)) ([6387665](https://github.com/ForeactLabs/OpenExecutive/commit/6387665d1c64b79e323eb54cddee066d88c1e8d7))
* **ui:** let a page name a skipped ask in its own words ([#1047](https://github.com/ForeactLabs/OpenExecutive/issues/1047)) ([1495da9](https://github.com/ForeactLabs/OpenExecutive/commit/1495da9f0750b1e182625fc86a59ebf946647271))
* **ui:** put Home alone at the top of the main menu ([#1031](https://github.com/ForeactLabs/OpenExecutive/issues/1031)) ([3249bb5](https://github.com/ForeactLabs/OpenExecutive/commit/3249bb5cc63bdfe5c4a69c56772632e7ee3d05cb))
* **ui:** put Skip beside Do it and let a card be swiped away ([#1048](https://github.com/ForeactLabs/OpenExecutive/issues/1048)) ([ff77540](https://github.com/ForeactLabs/OpenExecutive/commit/ff77540bfc420505e9436a48bff8f2d405f33f4c))
* **ui:** show Delegate as the jobs it handles, with the level as a dial ([#1076](https://github.com/ForeactLabs/OpenExecutive/issues/1076)) ([186c790](https://github.com/ForeactLabs/OpenExecutive/commit/186c790918b0f5c5467c5e3cb68059b3a31e68de))
* **ui:** show Texts like Chats: search, by day or person, one line each ([#1036](https://github.com/ForeactLabs/OpenExecutive/issues/1036)) ([a130d28](https://github.com/ForeactLabs/OpenExecutive/commit/a130d284067d82eaa2fa072b478b17ab56ccf52e))
* **ui:** tag Texts as Beta and rename the Talk heading to Conversations ([#1039](https://github.com/ForeactLabs/OpenExecutive/issues/1039)) ([7009faf](https://github.com/ForeactLabs/OpenExecutive/commit/7009fafa90ceb6fb094e67a183fb731601470258))
* **ui:** text someone from the Texts page without going to the chat ([#1038](https://github.com/ForeactLabs/OpenExecutive/issues/1038)) ([0fa5d34](https://github.com/ForeactLabs/OpenExecutive/commit/0fa5d345206a673a98eda3dfd13606f558c5ce6c))
* **ui:** walk through Texts setup on the Texts page ([#1030](https://github.com/ForeactLabs/OpenExecutive/issues/1030)) ([12ee271](https://github.com/ForeactLabs/OpenExecutive/commit/12ee271be3b902657bcc4c90415ee63872fb3423))
* **workflows:** allow any interval cadence, hourly included ([#1062](https://github.com/ForeactLabs/OpenExecutive/issues/1062)) ([e447ca0](https://github.com/ForeactLabs/OpenExecutive/commit/e447ca0f8ed303dc123f9b830185975a7ab58a61))


### Fixed

* **api:** keep agent, voice and initiative changes to the principal ([#1063](https://github.com/ForeactLabs/OpenExecutive/issues/1063)) ([0efe42f](https://github.com/ForeactLabs/OpenExecutive/commit/0efe42f607094935926d53fef68f56594e3a4b36))
* **api:** keep company profile edits to People administration ([#1065](https://github.com/ForeactLabs/OpenExecutive/issues/1065)) ([714b1e8](https://github.com/ForeactLabs/OpenExecutive/commit/714b1e89464fcd043b8f30fe363b6c75a6aa82a7))
* **briefing:** count a held teammate brief as told only once it is sent ([#1018](https://github.com/ForeactLabs/OpenExecutive/issues/1018)) ([2bd763a](https://github.com/ForeactLabs/OpenExecutive/commit/2bd763aacd266d333cda31358a78ce5048e9a307))
* **briefing:** never offer a step to the person it is offered to ([#1064](https://github.com/ForeactLabs/OpenExecutive/issues/1064)) ([311a202](https://github.com/ForeactLabs/OpenExecutive/commit/311a2020a9aac20189581b549dd5cb706691a5f1))
* **briefing:** read First look's calendar in windows so meetings ahead are kept ([#1046](https://github.com/ForeactLabs/OpenExecutive/issues/1046)) ([6b3ad90](https://github.com/ForeactLabs/OpenExecutive/commit/6b3ad905b3e050bda7f41caf3f84943a83cbff70))
* **briefing:** settle an asked-back step once its chat says how it went ([#1050](https://github.com/ForeactLabs/OpenExecutive/issues/1050)) ([ff5f0cb](https://github.com/ForeactLabs/OpenExecutive/commit/ff5f0cb90578a108128f93fdbb50cc4b318c9e48))
* **browser:** find tabs in every window from a chat ([#1070](https://github.com/ForeactLabs/OpenExecutive/issues/1070)) ([ae7ac82](https://github.com/ForeactLabs/OpenExecutive/commit/ae7ac82f791605d01ebd177517ae4c75d4397910))
* **chat:** leave an unfinished web search out of the next request ([#1072](https://github.com/ForeactLabs/OpenExecutive/issues/1072)) ([fb777c4](https://github.com/ForeactLabs/OpenExecutive/commit/fb777c463398670fab5fc0ab99d024fbe917373f))
* **chat:** name a Do it chat by its step and say when its turn was lost ([#1051](https://github.com/ForeactLabs/OpenExecutive/issues/1051)) ([947b5f4](https://github.com/ForeactLabs/OpenExecutive/commit/947b5f491281e336b704f7ef017a59e972042e44))
* **chat:** send chat times in UTC ([#1087](https://github.com/ForeactLabs/OpenExecutive/issues/1087)) ([993c696](https://github.com/ForeactLabs/OpenExecutive/commit/993c696f7b9a81c5bc390bb39d6d8e952a2c17d5))
* **chat:** show a link with an attribute list as a plain link ([#1011](https://github.com/ForeactLabs/OpenExecutive/issues/1011)) ([f7ba9c2](https://github.com/ForeactLabs/OpenExecutive/commit/f7ba9c2f49da30a76c64f3376dfd377cd5ccddea))
* **delegate:** count only what nobody asked for as on its own, and every held card as asked first ([#1082](https://github.com/ForeactLabs/OpenExecutive/issues/1082)) ([a367b53](https://github.com/ForeactLabs/OpenExecutive/commit/a367b533d87b38d26e6462002b74a4cf9512c990))
* **delegation:** keep gate, door and wifi codes, and read a long text list in full ([#1017](https://github.com/ForeactLabs/OpenExecutive/issues/1017)) ([8cd4de8](https://github.com/ForeactLabs/OpenExecutive/commit/8cd4de83c513251b4bcdd08487fc779174e48679))
* **delegation:** press Send once the page settles, read the whole text list, keep Messages grouped ([#1014](https://github.com/ForeactLabs/OpenExecutive/issues/1014)) ([ae885f9](https://github.com/ForeactLabs/OpenExecutive/commit/ae885f9ebd538aaa1d251d11498e0e2246c16f7f))
* **delegation:** show a text in Done for you only once it went, as sent by you ([#1012](https://github.com/ForeactLabs/OpenExecutive/issues/1012)) ([ba8c86a](https://github.com/ForeactLabs/OpenExecutive/commit/ba8c86a02674f244fd7eaafa07df4d6f8fe2a202))
* **integrations:** bring Google Messages on screen for the Send press ([#1019](https://github.com/ForeactLabs/OpenExecutive/issues/1019)) ([359e902](https://github.com/ForeactLabs/OpenExecutive/commit/359e902008f596a2e82a12a5be0812b800c60a42))
* **integrations:** catch codes beside a home code and say "from your phone" on sent texts ([#1023](https://github.com/ForeactLabs/OpenExecutive/issues/1023)) ([42362ce](https://github.com/ForeactLabs/OpenExecutive/commit/42362ce3e5c7092f129f7697e08823e77773970a))
* **integrations:** harden the texts press and keep home codes ([#1022](https://github.com/ForeactLabs/OpenExecutive/issues/1022)) ([45ec8b2](https://github.com/ForeactLabs/OpenExecutive/commit/45ec8b2bf734b4c6c0da108041a5dd00b3961e6b))
* **integrations:** press Send from the front only when the words stayed in the box ([#1021](https://github.com/ForeactLabs/OpenExecutive/issues/1021)) ([508335c](https://github.com/ForeactLabs/OpenExecutive/commit/508335c923d922d43c3a27b6afd6ac7b57419d2c))
* **memory:** keep answered questions off Questions I could not answer ([#1079](https://github.com/ForeactLabs/OpenExecutive/issues/1079)) ([13fcd3a](https://github.com/ForeactLabs/OpenExecutive/commit/13fcd3aa4d6a5f9fa8951bd27d0411ee93c088c9))
* **memory:** keep answers and who people are, not errands, from chat ([#1034](https://github.com/ForeactLabs/OpenExecutive/issues/1034)) ([565a1e1](https://github.com/ForeactLabs/OpenExecutive/commit/565a1e1f262c719691eb2edd23f280b9b21b1b8e))
* **memory:** keep what people tell the Executive and sort figures into Work and Personal ([#1055](https://github.com/ForeactLabs/OpenExecutive/issues/1055)) ([1968717](https://github.com/ForeactLabs/OpenExecutive/commit/19687170107d3e21e62457d54f9cca4cb4673fb2))
* **memory:** read a card's question when noting its answer, and keep background facts off every email ([#1057](https://github.com/ForeactLabs/OpenExecutive/issues/1057)) ([78a0d03](https://github.com/ForeactLabs/OpenExecutive/commit/78a0d03f8fba13f931382476597d9dc719ce8cc4))
* **monitoring:** tell a slowly growing page count and keep the check note true ([#1025](https://github.com/ForeactLabs/OpenExecutive/issues/1025)) ([2daa56e](https://github.com/ForeactLabs/OpenExecutive/commit/2daa56e7bf5274d3e832f51d626e3acc9fefb5bd))
* **orchestrator:** keep words meant for the Executive off Done for you ([#1037](https://github.com/ForeactLabs/OpenExecutive/issues/1037)) ([ef101c1](https://github.com/ForeactLabs/OpenExecutive/commit/ef101c14e8435025d8e28e25bf216462c836fc05))
* **orchestrator:** let the Executive see, move and cancel booked texts ([#1066](https://github.com/ForeactLabs/OpenExecutive/issues/1066)) ([44d233f](https://github.com/ForeactLabs/OpenExecutive/commit/44d233f3e5eb5b7624769be245680ab2b98a4aa7))
* **people:** keep fields an upsert_person update leaves out ([#1040](https://github.com/ForeactLabs/OpenExecutive/issues/1040)) ([b5191ce](https://github.com/ForeactLabs/OpenExecutive/commit/b5191ceb018981409d7c21169985f9e946ae5a6f))
* **people:** leave fields the viewer can't see alone when they save a person ([#1061](https://github.com/ForeactLabs/OpenExecutive/issues/1061)) ([2ca8692](https://github.com/ForeactLabs/OpenExecutive/commit/2ca869204efb0c4799546cfe6841a48218d0beea))
* **people:** say "you" to the reader instead of their own name ([#1044](https://github.com/ForeactLabs/OpenExecutive/issues/1044)) ([85e2fd7](https://github.com/ForeactLabs/OpenExecutive/commit/85e2fd781975c59fefdede7aa72852783ede68e3))
* **take-on:** say "you" where an offer names its reader ([#1059](https://github.com/ForeactLabs/OpenExecutive/issues/1059)) ([32a76bd](https://github.com/ForeactLabs/OpenExecutive/commit/32a76bd61a4d2b4f6693a125ba12940037a3e361))
* **texts:** reach the person when they ask to be texted themselves ([#1067](https://github.com/ForeactLabs/OpenExecutive/issues/1067)) ([a8fc1d9](https://github.com/ForeactLabs/OpenExecutive/commit/a8fc1d96512ed48e973a591f15b457a60fd89835))
* **texts:** show a text as sent once it comes back as theirs ([#1035](https://github.com/ForeactLabs/OpenExecutive/issues/1035)) ([a310c76](https://github.com/ForeactLabs/OpenExecutive/commit/a310c76c52bcb3ef5f4500439291aeaba48fab81))
* **ui:** move the Handled dial with the arrow keys ([#1078](https://github.com/ForeactLabs/OpenExecutive/issues/1078)) ([6ab52d8](https://github.com/ForeactLabs/OpenExecutive/commit/6ab52d83acd70c2ef7404f467b2b3ba7f82cba33))
* **ui:** say "You're all caught up." on Home when nothing needs you ([#1077](https://github.com/ForeactLabs/OpenExecutive/issues/1077)) ([2128d1a](https://github.com/ForeactLabs/OpenExecutive/commit/2128d1acaf7fce0f5c177626e2d537f0da04f7c0))
* **ui:** show a card's Do it is working, then done ([#1028](https://github.com/ForeactLabs/OpenExecutive/issues/1028)) ([f5e8b82](https://github.com/ForeactLabs/OpenExecutive/commit/f5e8b827a6d6438a0e9de0915936e6834a8b7a74))
* **ui:** stop showing 0 things the Executive now gets right on Learning ([#1080](https://github.com/ForeactLabs/OpenExecutive/issues/1080)) ([a4202e9](https://github.com/ForeactLabs/OpenExecutive/commit/a4202e973d26b8b7b0a777991190d7fc073bba08))
* **workflows:** name the workflow in a run's message, not "the run" ([#1029](https://github.com/ForeactLabs/OpenExecutive/issues/1029)) ([0bb1aa6](https://github.com/ForeactLabs/OpenExecutive/commit/0bb1aa6e0b20ad096aeb9db1e708e4dbc24f0645))

## [0.8.0](https://github.com/ForeactLabs/OpenExecutive/compare/v0.7.8...v0.8.0) (2026-11-26)


### ⚠ BREAKING CHANGES

* **delegation:** send as you through the one gate, with one In training ([#986](https://github.com/ForeactLabs/OpenExecutive/issues/986))

### Added

* **briefing:** offer a few real steps on Home with I can also take on ([#985](https://github.com/ForeactLabs/OpenExecutive/issues/985)) ([aa4627d](https://github.com/ForeactLabs/OpenExecutive/commit/aa4627d83664b27819be097f379a50dba4052df7))
* **briefing:** tidy waiting steps the rules no longer hold ([#980](https://github.com/ForeactLabs/OpenExecutive/issues/980)) ([beef8da](https://github.com/ForeactLabs/OpenExecutive/commit/beef8daaddbed8ff3fd83d580511c4407eb59c1e))
* **chat:** let the mic work with a Gemini key or the browser's own speech ([#1001](https://github.com/ForeactLabs/OpenExecutive/issues/1001)) ([c14631f](https://github.com/ForeactLabs/OpenExecutive/commit/c14631fbb4b25b1c31607622072255087e4998c1))
* **delegation:** read and send texts through Google Messages in the browser extension ([#991](https://github.com/ForeactLabs/OpenExecutive/issues/991)) ([bdaf241](https://github.com/ForeactLabs/OpenExecutive/commit/bdaf241d2b71b59e47dc3c534c7e10284e7d82e8))
* **providers:** run Claude on a company's own Amazon Bedrock or Google Vertex AI ([#999](https://github.com/ForeactLabs/OpenExecutive/issues/999)) ([dbfa546](https://github.com/ForeactLabs/OpenExecutive/commit/dbfa5468c5cc36700dc8c4aa91059b25bfcc8bee))
* **providers:** run models a company deploys in its own Azure account ([#997](https://github.com/ForeactLabs/OpenExecutive/issues/997)) ([c4c819f](https://github.com/ForeactLabs/OpenExecutive/commit/c4c819f4271ab8633b58c06916bef0d7772e1001))
* **providers:** send Gemini and Grok to Google's and xAI's own keys ([#998](https://github.com/ForeactLabs/OpenExecutive/issues/998)) ([2537573](https://github.com/ForeactLabs/OpenExecutive/commit/25375737a839e4bef196a9a082f6caf336effcbc))
* **ui:** press Send in Google Messages with a real click through Chrome ([#1006](https://github.com/ForeactLabs/OpenExecutive/issues/1006)) ([60ca762](https://github.com/ForeactLabs/OpenExecutive/commit/60ca762e9bde3184e34dc643d897815b4b665800))
* **ui:** put Texts under email on As you and show pairing in progress ([#1003](https://github.com/ForeactLabs/OpenExecutive/issues/1003)) ([f27d995](https://github.com/ForeactLabs/OpenExecutive/commit/f27d995ffb6641d7b7548c10bbd32fd2ade11724))
* **ui:** simplify Home into For you, What I'm doing and I could also ([#996](https://github.com/ForeactLabs/OpenExecutive/issues/996)) ([fbe9d49](https://github.com/ForeactLabs/OpenExecutive/commit/fbe9d497b96d069bdb900eac303cf469d8b53477))


### Fixed

* **alerts:** keep own watches private and tighten five prompts and audits ([#988](https://github.com/ForeactLabs/OpenExecutive/issues/988)) ([ed86de8](https://github.com/ForeactLabs/OpenExecutive/commit/ed86de8f18823382d8b7f1676a02d2451fefbdf7))
* **briefing:** keep a teammate's steps off the owner's Home ([#995](https://github.com/ForeactLabs/OpenExecutive/issues/995)) ([aa40f16](https://github.com/ForeactLabs/OpenExecutive/commit/aa40f162157207d33906d604db13e5f549ec0e28))
* **briefing:** shorten the Careful reason on Waiting on rows ([#981](https://github.com/ForeactLabs/OpenExecutive/issues/981)) ([adb103b](https://github.com/ForeactLabs/OpenExecutive/commit/adb103ba89a5efbd68cfa8603720afc211492d00))
* **briefing:** show a follow-up's short title, not its instruction ([#984](https://github.com/ForeactLabs/OpenExecutive/issues/984)) ([7acd49f](https://github.com/ForeactLabs/OpenExecutive/commit/7acd49fd1a8c18c05f5f132a385473606e88484e))
* **chat:** end every background turn by its deadline and always report it ([#979](https://github.com/ForeactLabs/OpenExecutive/issues/979)) ([d6a6664](https://github.com/ForeactLabs/OpenExecutive/commit/d6a6664965765026e1cf90b7cba46ab99d04f491))
* **delegation:** send as you through the one gate, with one In training ([#986](https://github.com/ForeactLabs/OpenExecutive/issues/986)) ([0b4bbc5](https://github.com/ForeactLabs/OpenExecutive/commit/0b4bbc5f1b4034ce175cec801afce3bb82958722))
* **email:** treat proven mail from a teammate as them asking ([#976](https://github.com/ForeactLabs/OpenExecutive/issues/976)) ([92c3633](https://github.com/ForeactLabs/OpenExecutive/commit/92c3633a65206a5ca4ca07d29ca489b0f141fa29))
* **memory:** let the chat look-back see what happened and put it right ([#992](https://github.com/ForeactLabs/OpenExecutive/issues/992)) ([95075db](https://github.com/ForeactLabs/OpenExecutive/commit/95075db114af376ed321bc1cb853345afc0229f1))
* **orchestrator:** leave a card for the person's tap to turn on As you from chat ([#993](https://github.com/ForeactLabs/OpenExecutive/issues/993)) ([0d5164a](https://github.com/ForeactLabs/OpenExecutive/commit/0d5164a8e786ed593f3fa748045057e49a10b486))
* **orchestrator:** let Balanced wait only on its own reasons ([#982](https://github.com/ForeactLabs/OpenExecutive/issues/982)) ([7c504ec](https://github.com/ForeactLabs/OpenExecutive/commit/7c504ec16f2de755585ce6c1dfcdac7a05f649d8))
* **orchestrator:** run an approved script card and keep two slips out of Home ([#994](https://github.com/ForeactLabs/OpenExecutive/issues/994)) ([da4eb65](https://github.com/ForeactLabs/OpenExecutive/commit/da4eb655feb3add7e1ac9e155b31b5ea7ef6772e))
* **orchestrator:** run app actions from chat through the one gate ([#989](https://github.com/ForeactLabs/OpenExecutive/issues/989)) ([55e2b47](https://github.com/ForeactLabs/OpenExecutive/commit/55e2b47db4130da47cea77019c553a8741631220))
* **orchestrator:** run the rest of a turn at Balanced after a flagged read ([#977](https://github.com/ForeactLabs/OpenExecutive/issues/977)) ([6c391c2](https://github.com/ForeactLabs/OpenExecutive/commit/6c391c26ce6838d48463f59422aaeb9c16937d74))
* **providers:** raise the anthropic floor and keep Anthropic's headers off the clouds ([#1000](https://github.com/ForeactLabs/OpenExecutive/issues/1000)) ([8c2a28a](https://github.com/ForeactLabs/OpenExecutive/commit/8c2a28ac970a058ccf4eb9fb34411ab715af60cf))
* **scheduler:** never drop a follow-up on the run's own judgement ([#983](https://github.com/ForeactLabs/OpenExecutive/issues/983)) ([5db9b40](https://github.com/ForeactLabs/OpenExecutive/commit/5db9b4096df693530624105dfb901ed09ed3696e))
* **ui:** keep the owner off setup while the backend can't be reached ([#1002](https://github.com/ForeactLabs/OpenExecutive/issues/1002)) ([5674d36](https://github.com/ForeactLabs/OpenExecutive/commit/5674d363817828a90fcee153080e2a643b2e4bfc))
* **ui:** look for the editable box to type in on Google Messages first ([#1004](https://github.com/ForeactLabs/OpenExecutive/issues/1004)) ([9ab420d](https://github.com/ForeactLabs/OpenExecutive/commit/9ab420dd0682ada7a6f09c5a9e12313d3e6e1b2b))
* **ui:** press the Send button that is on screen in Google Messages ([#1005](https://github.com/ForeactLabs/OpenExecutive/issues/1005)) ([5772453](https://github.com/ForeactLabs/OpenExecutive/commit/5772453d6bb9ca59736fe23cf8d0de8cd4fd3384))

## [0.7.8](https://github.com/ForeactLabs/OpenExecutive/compare/v0.7.7...v0.7.8) (2026-11-24)


### Added

* **alerts:** tidy up Needs you on its own, each with why and Undo ([#969](https://github.com/ForeactLabs/OpenExecutive/issues/969)) ([663881a](https://github.com/ForeactLabs/OpenExecutive/commit/663881a167ea65175596004ad3c19d631e3bf937))
* **chat:** give a chat turn one web search budget ([#963](https://github.com/ForeactLabs/OpenExecutive/issues/963)) ([da12e5a](https://github.com/ForeactLabs/OpenExecutive/commit/da12e5a267c0df13a7a030b54ed9e5ae27e31754))
* **delegation:** let every email card go from the Executive, and show tables as tables ([#938](https://github.com/ForeactLabs/OpenExecutive/issues/938)) ([f720585](https://github.com/ForeactLabs/OpenExecutive/commit/f720585b3adf48bd88d7d24fca1672ae7245d121))
* **monitoring:** watch your own inbox from the watch list ([#949](https://github.com/ForeactLabs/OpenExecutive/issues/949)) ([4a55d9e](https://github.com/ForeactLabs/OpenExecutive/commit/4a55d9ef5fd420361ef1e3e15c32687cda6da414))
* **orchestrator:** add topic rules and a card's Next time rule, and stop wrong someone-new and contract holds ([#952](https://github.com/ForeactLabs/OpenExecutive/issues/952)) ([a95dea5](https://github.com/ForeactLabs/OpenExecutive/commit/a95dea5969bf14dc81302992e74d252703458ecd))
* **watchlist:** watch the Executive's inbox, join the thread's card, ping if nothing comes ([#974](https://github.com/ForeactLabs/OpenExecutive/issues/974)) ([418a0b3](https://github.com/ForeactLabs/OpenExecutive/commit/418a0b37dc7ddbfe6dd9f3b28d21f8ec352e084e))


### Fixed

* **alerts:** email an alert to its own person, not the Executive's mailbox ([#959](https://github.com/ForeactLabs/OpenExecutive/issues/959)) ([9ba08ad](https://github.com/ForeactLabs/OpenExecutive/commit/9ba08ad159378335de93e73c94bd7cf32470799d))
* **alerts:** show a teammate's card only to them and whom it is for ([#961](https://github.com/ForeactLabs/OpenExecutive/issues/961)) ([627a5ed](https://github.com/ForeactLabs/OpenExecutive/commit/627a5ed8ed54bc1ec4a3133a9b5cae036505a350))
* **alerts:** show names, not numbers, on a waiting step's card ([#958](https://github.com/ForeactLabs/OpenExecutive/issues/958)) ([59897b7](https://github.com/ForeactLabs/OpenExecutive/commit/59897b7c7c5be2c9f2f79e37f69304a8b2d268f8))
* **approvals:** never put a step only its speaker can do on a card ([#953](https://github.com/ForeactLabs/OpenExecutive/issues/953)) ([7025cb7](https://github.com/ForeactLabs/OpenExecutive/commit/7025cb7f2e398f0f042aef16a08dcc1dd7beaeff))
* **approvals:** quote the amount an amount rule saw in why a step waits ([#957](https://github.com/ForeactLabs/OpenExecutive/issues/957)) ([db1ea17](https://github.com/ForeactLabs/OpenExecutive/commit/db1ea17d568384beedc5fc69c6161f016d03252a))
* **approvals:** read money only in what a step sends or pays ([#947](https://github.com/ForeactLabs/OpenExecutive/issues/947)) ([b03d14d](https://github.com/ForeactLabs/OpenExecutive/commit/b03d14d6c863b065ebaaa02fa97351e4581edd17))
* **approvals:** remember "on its own from now on" for the kind of step ([#965](https://github.com/ForeactLabs/OpenExecutive/issues/965)) ([8cb2d04](https://github.com/ForeactLabs/OpenExecutive/commit/8cb2d045315f88fb697bd43d532db7796382a5f0))
* **approvals:** send an approved email with the asker's own document attached ([#962](https://github.com/ForeactLabs/OpenExecutive/issues/962)) ([e22e9b2](https://github.com/ForeactLabs/OpenExecutive/commit/e22e9b2383c3e51b4f408864401e9b8b80879cd6))
* **auth:** keep a signed request good for 2 minutes ([#939](https://github.com/ForeactLabs/OpenExecutive/issues/939)) ([820fd4e](https://github.com/ForeactLabs/OpenExecutive/commit/820fd4e6b6ae82bab3036743cae1520024b3b496))
* **browser:** keep a browser busy with a stuck step connected ([#937](https://github.com/ForeactLabs/OpenExecutive/issues/937)) ([ebc3d9d](https://github.com/ForeactLabs/OpenExecutive/commit/ebc3d9d0261ffa7191611272a324fe2371448d13))
* **chat:** put a doubtful figure through with the doubt said ([#968](https://github.com/ForeactLabs/OpenExecutive/issues/968)) ([7199670](https://github.com/ForeactLabs/OpenExecutive/commit/7199670d3f78bc46c61dca10caac2cc281f44374))
* **chat:** show each turn what the speaker asked for lately so a repeated ask isn't done twice ([#944](https://github.com/ForeactLabs/OpenExecutive/issues/944)) ([31f2abb](https://github.com/ForeactLabs/OpenExecutive/commit/31f2abbd2710008981f63295e99df493d3a66b2d))
* **chat:** sign a draft the person sends themselves with their name ([#942](https://github.com/ForeactLabs/OpenExecutive/issues/942)) ([91288fd](https://github.com/ForeactLabs/OpenExecutive/commit/91288fd5df1ac26db3075be005432dcc8ebd2ab0))
* **integrations:** tell the Executive what is really connected, and fix held steps, file links and follow-ups ([#950](https://github.com/ForeactLabs/OpenExecutive/issues/950)) ([6031449](https://github.com/ForeactLabs/OpenExecutive/commit/60314496f13ef5b90fced2232733b6afc3bc6b6e))
* keep company resets to the principal and read sent PDFs in a child process ([#960](https://github.com/ForeactLabs/OpenExecutive/issues/960)) ([a3351b7](https://github.com/ForeactLabs/OpenExecutive/commit/a3351b70554c8c8ec921e9ca14bae322b2184432))
* **memory:** send a standing wait rule said in chat to Your rules ([#955](https://github.com/ForeactLabs/OpenExecutive/issues/955)) ([da3173f](https://github.com/ForeactLabs/OpenExecutive/commit/da3173f621827b204cddeca99a7a2cf9f9f04488))
* **memory:** use a one-kind example for a wait rule said in chat ([#956](https://github.com/ForeactLabs/OpenExecutive/issues/956)) ([8ce4024](https://github.com/ForeactLabs/OpenExecutive/commit/8ce402450ac6c219301045fff60cd308bb42bd56))
* **onboarding:** make the setup saves follow the People role rule ([#975](https://github.com/ForeactLabs/OpenExecutive/issues/975)) ([500bac8](https://github.com/ForeactLabs/OpenExecutive/commit/500bac897955adaa13b1428374f1c4be0cd14122))
* **orchestrator:** check every "I messaged her" line against a real send ([#964](https://github.com/ForeactLabs/OpenExecutive/issues/964)) ([9bb7b4f](https://github.com/ForeactLabs/OpenExecutive/commit/9bb7b4f7a30f3ef18c9dd525b9250c9b349bd476))
* **orchestrator:** make repeating asks real repeats and check claimed repeats and watches ([#943](https://github.com/ForeactLabs/OpenExecutive/issues/943)) ([ea6f002](https://github.com/ForeactLabs/OpenExecutive/commit/ea6f002b88d486508652bcc02c388925971454c4))
* **orchestrator:** send one clean answer, not working notes ([#946](https://github.com/ForeactLabs/OpenExecutive/issues/946)) ([0066450](https://github.com/ForeactLabs/OpenExecutive/commit/00664501a6370e746c6f37da48c4fa5d628577b0))
* **people:** say a refused roster change plainly and pass it to no one ([#945](https://github.com/ForeactLabs/OpenExecutive/issues/945)) ([ce31001](https://github.com/ForeactLabs/OpenExecutive/commit/ce31001aecee930fb8bec9c4efbd9b7fc0310dff))
* **people:** show the whole message on the someone-new card ([#966](https://github.com/ForeactLabs/OpenExecutive/issues/966)) ([daacb6b](https://github.com/ForeactLabs/OpenExecutive/commit/daacb6b52627e4ceb135a36d6ee082a3b368d5fd))
* **scheduling:** read every time on the company's clock ([#948](https://github.com/ForeactLabs/OpenExecutive/issues/948)) ([d593e39](https://github.com/ForeactLabs/OpenExecutive/commit/d593e39abbf13f33740c9f0246fa84d7033aef27))
* **tasks:** keep a task from someone's own chat to them and its assignee ([#967](https://github.com/ForeactLabs/OpenExecutive/issues/967)) ([0864e61](https://github.com/ForeactLabs/OpenExecutive/commit/0864e61bc72276952facd94c52acf5cd77f0a90f))
* **today:** date an approved step in Done for you when it went out ([#940](https://github.com/ForeactLabs/OpenExecutive/issues/940)) ([683c410](https://github.com/ForeactLabs/OpenExecutive/commit/683c4105e04f8367aff2f859a89dfc5430b61569))

## [0.7.7](https://github.com/ForeactLabs/OpenExecutive/compare/v0.7.6...v0.7.7) (2026-11-18)


### Added

* **alerts:** give every card options and one "Or tell me" box ([#921](https://github.com/ForeactLabs/OpenExecutive/issues/921)) ([0d42d34](https://github.com/ForeactLabs/OpenExecutive/commit/0d42d34c0f622296300c037b455f734f63eec31d))
* **alerts:** give held step and email reply cards options and Or tell me ([#924](https://github.com/ForeactLabs/OpenExecutive/issues/924)) ([2706d2f](https://github.com/ForeactLabs/OpenExecutive/commit/2706d2f64ce32bc2caf510591f1927a37d6e1198))
* **alerts:** make held cards say who they wait on and why, and let Google Doc appends run ([#930](https://github.com/ForeactLabs/OpenExecutive/issues/930)) ([ad93df0](https://github.com/ForeactLabs/OpenExecutive/commit/ad93df034b54624977196cf01ff011624de006d4))
* **chat:** approve a held step right in the chat and carry on ([#932](https://github.com/ForeactLabs/OpenExecutive/issues/932)) ([253e63e](https://github.com/ForeactLabs/OpenExecutive/commit/253e63eb9ba3589b38f1d6a5d7e718a264ff0728))
* **delegation:** join a follow-up email to its card and show its work as it runs ([#908](https://github.com/ForeactLabs/OpenExecutive/issues/908)) ([2015b5c](https://github.com/ForeactLabs/OpenExecutive/commit/2015b5c65dcbb7ba2d54af91fccc4843e93a97ea))
* **delegation:** keep one version of a reply card's words and put the talk under Send ([#935](https://github.com/ForeactLabs/OpenExecutive/issues/935)) ([b89463b](https://github.com/ForeactLabs/OpenExecutive/commit/b89463b5f884162116d4f33cd254b502433aedef))
* **delegation:** let a reply card send from the Executive, with you on cc ([#918](https://github.com/ForeactLabs/OpenExecutive/issues/918)) ([9386eb9](https://github.com/ForeactLabs/OpenExecutive/commit/9386eb9914d1d66d3d6add5fd2e7382e40e5da8e))
* **integrations:** give chat app cards the app's words and options ([#926](https://github.com/ForeactLabs/OpenExecutive/issues/926)) ([a5988bd](https://github.com/ForeactLabs/OpenExecutive/commit/a5988bd547d155ea68de5d9c5d136607d5a5ffea))
* **integrations:** take "Or tell me" words on a card in Slack and Google Chat ([#927](https://github.com/ForeactLabs/OpenExecutive/issues/927)) ([9984ba5](https://github.com/ForeactLabs/OpenExecutive/commit/9984ba5cc7c1660c0a4b86db467fd8d641b9e354))
* **memory:** show a note as "You said …" to its owner ([#903](https://github.com/ForeactLabs/OpenExecutive/issues/903)) ([207a948](https://github.com/ForeactLabs/OpenExecutive/commit/207a948e7dc9cb7ebf6562005bc2c20d23200392))
* **orchestrator:** read in parts from the model's own limits and never stop at a step count ([#922](https://github.com/ForeactLabs/OpenExecutive/issues/922)) ([0912c74](https://github.com/ForeactLabs/OpenExecutive/commit/0912c74b16e14503793138dc243ef5971ef25316))
* **ui:** outline the ask box in the accent ([#933](https://github.com/ForeactLabs/OpenExecutive/issues/933)) ([8571f6a](https://github.com/ForeactLabs/OpenExecutive/commit/8571f6a760d84bd90c91928fe54801f335395488))
* **workflows:** run background passes in one loop with no step count ([#923](https://github.com/ForeactLabs/OpenExecutive/issues/923)) ([62fc312](https://github.com/ForeactLabs/OpenExecutive/commit/62fc31250afda989f45e773b2153d68bb2d0f400))


### Fixed

* **alerts:** find an approved step's tool again when Approve runs after an update ([#934](https://github.com/ForeactLabs/OpenExecutive/issues/934)) ([d1656c1](https://github.com/ForeactLabs/OpenExecutive/commit/d1656c100eda6e4ee2363613e6c61950010d98ae))
* **alerts:** keep a card when its review fails or is cut off ([#905](https://github.com/ForeactLabs/OpenExecutive/issues/905)) ([ce72454](https://github.com/ForeactLabs/OpenExecutive/commit/ce72454686ce06e1ec3648c77c5fccf0a40ef2ca))
* **approvals:** honor Goes rules for someone new and keep put-away cards closed ([#915](https://github.com/ForeactLabs/OpenExecutive/issues/915)) ([3d0e318](https://github.com/ForeactLabs/OpenExecutive/commit/3d0e3180fd29297ce491ac256b901ca68d2e6aa4))
* **approvals:** stop holding page opens and team file writes that reach no one ([#936](https://github.com/ForeactLabs/OpenExecutive/issues/936)) ([c74829b](https://github.com/ForeactLabs/OpenExecutive/commit/c74829be031310f26d3e068dd9e642abae2d2f09))
* **briefing:** say what changed on a watch on Home ([#931](https://github.com/ForeactLabs/OpenExecutive/issues/931)) ([9c83def](https://github.com/ForeactLabs/OpenExecutive/commit/9c83def7d87ff7cd3b5cf92ee717345e51afb7c0))
* **chat:** draw charts as images and keep one main area on Home ([#913](https://github.com/ForeactLabs/OpenExecutive/issues/913)) ([4aae695](https://github.com/ForeactLabs/OpenExecutive/commit/4aae695167b5d9d1905287192d16fab1593cff39))
* **chat:** say whose mailbox a mail step reads ([#916](https://github.com/ForeactLabs/OpenExecutive/issues/916)) ([69ebdfd](https://github.com/ForeactLabs/OpenExecutive/commit/69ebdfda383ca269b2330008e2f4c6a50bf59182))
* **delegation:** read the email someone forwarded instead of dropping it ([#920](https://github.com/ForeactLabs/OpenExecutive/issues/920)) ([b3e8697](https://github.com/ForeactLabs/OpenExecutive/commit/b3e8697fb144a185edb0353cb52df1700f753562))
* **delegation:** stop holding inbox replies by any daily count ([#911](https://github.com/ForeactLabs/OpenExecutive/issues/911)) ([8943262](https://github.com/ForeactLabs/OpenExecutive/commit/8943262de235c2ca4979e340a628aa4ccb62cab8))
* **fixtures:** make Reset everything clear every company table ([#909](https://github.com/ForeactLabs/OpenExecutive/issues/909)) ([af31f5c](https://github.com/ForeactLabs/OpenExecutive/commit/af31f5ca1dbc64521a0f63efd2112de8919d2a6f))
* **mail:** leave out the Executive's copy of a send that came back without an id ([#910](https://github.com/ForeactLabs/OpenExecutive/issues/910)) ([7c30d8e](https://github.com/ForeactLabs/OpenExecutive/commit/7c30d8edc551bfd7503e9bfa86329a0c183eeb0e))
* **memory:** stop logging Honcho calls that did nothing ([#902](https://github.com/ForeactLabs/OpenExecutive/issues/902)) ([7073999](https://github.com/ForeactLabs/OpenExecutive/commit/70739996243209e38e8dcf8b8333ff01cb820709))
* **orchestrator:** bring back step and read limits and cap specialist answers at 8,000 tokens ([#928](https://github.com/ForeactLabs/OpenExecutive/issues/928)) ([5831555](https://github.com/ForeactLabs/OpenExecutive/commit/5831555e99e58acee0a8f9ba6f9a94a05969a947))
* **orchestrator:** carry on when a round is cut off at the output limit ([#914](https://github.com/ForeactLabs/OpenExecutive/issues/914)) ([13d08e5](https://github.com/ForeactLabs/OpenExecutive/commit/13d08e533b628a0bdfb7a723687e6b0bda40b001))
* **ui:** refresh Home when its window comes back and every minute ([#919](https://github.com/ForeactLabs/OpenExecutive/issues/919)) ([f4cb9e9](https://github.com/ForeactLabs/OpenExecutive/commit/f4cb9e9adfec7b2b2d09885c0ce3b6db229b9237))
* **ui:** show each card button's own running words ([#907](https://github.com/ForeactLabs/OpenExecutive/issues/907)) ([a2fa577](https://github.com/ForeactLabs/OpenExecutive/commit/a2fa5771edeb6613d473fc72ad37b64dc66ed6b2))
* **ui:** show held-step cards in plain words for every app ([#906](https://github.com/ForeactLabs/OpenExecutive/issues/906)) ([240813e](https://github.com/ForeactLabs/OpenExecutive/commit/240813e77bc9366b91f13718fa0342bb496f9125))
* **workflows:** show a workflow's name, never its key, everywhere ([#929](https://github.com/ForeactLabs/OpenExecutive/issues/929)) ([7900127](https://github.com/ForeactLabs/OpenExecutive/commit/79001276e325425ca1ee26432a8833789cba6e6c))


### Changed

* **alerts:** read put-away state only for the cards a new card could join ([#917](https://github.com/ForeactLabs/OpenExecutive/issues/917)) ([d4b076e](https://github.com/ForeactLabs/OpenExecutive/commit/d4b076e6582a2ad3dc58ad40a6ba34aaadc33a0b))

## [0.7.6](https://github.com/ForeactLabs/OpenExecutive/compare/v0.7.5...v0.7.6) (2026-11-17)


### Added

* **alerts:** drop the card menu's link to a person's page ([#900](https://github.com/ForeactLabs/OpenExecutive/issues/900)) ([15929ae](https://github.com/ForeactLabs/OpenExecutive/commit/15929aed36f156c4b9afbbfd85ff51ef67c11680))
* **alerts:** make every card say what its button does ([#895](https://github.com/ForeactLabs/OpenExecutive/issues/895)) ([789f63f](https://github.com/ForeactLabs/OpenExecutive/commit/789f63f3338ea8cbc168f272b464adcee0bf31e2))
* **alerts:** stop watch cards repeating themselves or handing out look-ups ([#898](https://github.com/ForeactLabs/OpenExecutive/issues/898)) ([d05dbd9](https://github.com/ForeactLabs/OpenExecutive/commit/d05dbd92538e8ead1b00b9acb47f5ffbb8d516c6))
* **chat:** show a chat-started workflow's steps as they happen ([#887](https://github.com/ForeactLabs/OpenExecutive/issues/887)) ([132fc47](https://github.com/ForeactLabs/OpenExecutive/commit/132fc476641c1d816927bd26c8ffba97603c6a21))
* **integrations:** post announcements and department messages to Google Chat spaces ([#889](https://github.com/ForeactLabs/OpenExecutive/issues/889)) ([9eed644](https://github.com/ForeactLabs/OpenExecutive/commit/9eed64415f1fe302e3324c4d6aff36fd013344f9))
* **orchestrator:** tell the Executive how people reach it in Google Chat ([#884](https://github.com/ForeactLabs/OpenExecutive/issues/884)) ([c2bc574](https://github.com/ForeactLabs/OpenExecutive/commit/c2bc574a3ca028970caa6b760d4e7ba24fe78357))


### Fixed

* **alerts:** keep a personal card's words with the person it is for ([#888](https://github.com/ForeactLabs/OpenExecutive/issues/888)) ([c3a600c](https://github.com/ForeactLabs/OpenExecutive/commit/c3a600c5a1e44b5548e2b026f1a2f7be81957589))
* **approvals:** run a held card on its asker's tap, whichever gate held it ([#896](https://github.com/ForeactLabs/OpenExecutive/issues/896)) ([5d9728f](https://github.com/ForeactLabs/OpenExecutive/commit/5d9728f089f1ac5b82d2913d76919634f9cb2923))
* **approvals:** the owner's own ask meets Your rules and In training ([#894](https://github.com/ForeactLabs/OpenExecutive/issues/894)) ([1804e50](https://github.com/ForeactLabs/OpenExecutive/commit/1804e5058919e50fed8c4aa0d30b39c7a49a0610))
* **browser:** ask browser hand-overs in the chat and close their cards with them ([#881](https://github.com/ForeactLabs/OpenExecutive/issues/881)) ([61d2eaf](https://github.com/ForeactLabs/OpenExecutive/commit/61d2eafecb619a08d2e21e4bd7c6971fcc755dce))
* **chat:** greet back on a hello and show the logo on replies at phone width ([#883](https://github.com/ForeactLabs/OpenExecutive/issues/883)) ([48eccdd](https://github.com/ForeactLabs/OpenExecutive/commit/48eccdd0044d9b3000d2b3739398e2b0d9e4c6ff))
* **chat:** write suggestions for the reader and recheck access in shared chats ([#886](https://github.com/ForeactLabs/OpenExecutive/issues/886)) ([730ce28](https://github.com/ForeactLabs/OpenExecutive/commit/730ce285a6bd1f99bde92b977a69cc30bafcaf42))
* **memory:** put teammates' facts in force at once ([#880](https://github.com/ForeactLabs/OpenExecutive/issues/880)) ([1045c58](https://github.com/ForeactLabs/OpenExecutive/commit/1045c585df7a311801a77b84bbae9b92add14e07))
* **scheduler:** let a teammate's follow-up reach other people ([#899](https://github.com/ForeactLabs/OpenExecutive/issues/899)) ([bd67fcb](https://github.com/ForeactLabs/OpenExecutive/commit/bd67fcb8c3e6bf8dab19224d5556220e8336553d))
* **scheduler:** say where a follow-up's own message goes ([#897](https://github.com/ForeactLabs/OpenExecutive/issues/897)) ([47f6c22](https://github.com/ForeactLabs/OpenExecutive/commit/47f6c228df7cc9a340a8c1551e65099a797bc45f))

## [0.7.5](https://github.com/ForeactLabs/OpenExecutive/compare/v0.7.4...v0.7.5) (2026-11-16)


### Added

* **alerts:** change a card's plan from a reply on the card ([#845](https://github.com/ForeactLabs/OpenExecutive/issues/845)) ([cd8e0db](https://github.com/ForeactLabs/OpenExecutive/commit/cd8e0dba36982fac8e6431ca49b45d90e75108ca))
* **briefing:** count everything that waits on Home ([#869](https://github.com/ForeactLabs/OpenExecutive/issues/869)) ([0fd96b9](https://github.com/ForeactLabs/OpenExecutive/commit/0fd96b91bc67d17ce5f94bc6aa507432560b93d4))
* **briefing:** decide each Needs you card's words and buttons on the server ([#875](https://github.com/ForeactLabs/OpenExecutive/issues/875)) ([f1659ba](https://github.com/ForeactLabs/OpenExecutive/commit/f1659baf816fcd424ac815396c3a424f34ceed9a))
* **browser:** let the Executive use the person's own browser ([#834](https://github.com/ForeactLabs/OpenExecutive/issues/834)) ([c57fc58](https://github.com/ForeactLabs/OpenExecutive/commit/c57fc58175da25b3eabf222d8849052069cd1e0e))
* **chat:** show the speaker's recent chats so past work gets searched ([#846](https://github.com/ForeactLabs/OpenExecutive/issues/846)) ([04efd46](https://github.com/ForeactLabs/OpenExecutive/commit/04efd46f0ff0d05abafe3ced2aca232ccb674f08))
* **delegation:** read the connected mailbox's address from its credential file ([#861](https://github.com/ForeactLabs/OpenExecutive/issues/861)) ([925e3fb](https://github.com/ForeactLabs/OpenExecutive/commit/925e3fbdda26ce4b9059e87e7820a9e2a9812212))
* **mcp:** make an AI app's turn the person's own and add card answers and workflow runs ([#865](https://github.com/ForeactLabs/OpenExecutive/issues/865)) ([ad00bab](https://github.com/ForeactLabs/OpenExecutive/commit/ad00babf7993348c4d309ac80a8209c2e31b1723))
* **memory:** keep cards and decisions from one person's own chat to them ([#849](https://github.com/ForeactLabs/OpenExecutive/issues/849)) ([7885b2f](https://github.com/ForeactLabs/OpenExecutive/commit/7885b2f42df7935706cddded6e8d9ca951938b84))
* **ui:** list everything on its schedule on one Schedule page ([#870](https://github.com/ForeactLabs/OpenExecutive/issues/870)) ([53c8f34](https://github.com/ForeactLabs/OpenExecutive/commit/53c8f349221c973aaec12161622e6ae3d1d93da3))
* **ui:** make People one page with Needs a look on top ([#853](https://github.com/ForeactLabs/OpenExecutive/issues/853)) ([c9c6b02](https://github.com/ForeactLabs/OpenExecutive/commit/c9c6b026c9f1e7dfc21300a8f4311874afb55a92))
* **ui:** open Home with a headline and things to hand over ([#850](https://github.com/ForeactLabs/OpenExecutive/issues/850)) ([1535be8](https://github.com/ForeactLabs/OpenExecutive/commit/1535be86ec4fc8d8b5e5fe767ea99c38f1af6ce1))
* **ui:** put every Approvals setting on one page ([#867](https://github.com/ForeactLabs/OpenExecutive/issues/867)) ([ebd149a](https://github.com/ForeactLabs/OpenExecutive/commit/ebd149a89b3f2901c57e642a7f9a21ea3444a3e8))
* **ui:** rename Work → Documents to Made for you ([#868](https://github.com/ForeactLabs/OpenExecutive/issues/868)) ([dd3c8b1](https://github.com/ForeactLabs/OpenExecutive/commit/dd3c8b17d1981bc9dac37683fcbf788cad38b341))


### Fixed

* **alerts:** give one card per ask and log only real sends as done ([#848](https://github.com/ForeactLabs/OpenExecutive/issues/848)) ([cf19c2f](https://github.com/ForeactLabs/OpenExecutive/commit/cf19c2f1b9d5b47edc442f752ca5be059f19cbc6))
* **alerts:** join a follow-up the mailbox filed as a new thread to its card ([#852](https://github.com/ForeactLabs/OpenExecutive/issues/852)) ([b8aae30](https://github.com/ForeactLabs/OpenExecutive/commit/b8aae301eeecce9b963fe608ab2fa2f30890fc67))
* **alerts:** keep a passed-on message's card as written ([#844](https://github.com/ForeactLabs/OpenExecutive/issues/844)) ([4b1c6b4](https://github.com/ForeactLabs/OpenExecutive/commit/4b1c6b46aecd594f9694af3c95f15cd346fcf9e8))
* **alerts:** make passed-on messages notes and keep one card per chat ([#871](https://github.com/ForeactLabs/OpenExecutive/issues/871)) ([dd876f3](https://github.com/ForeactLabs/OpenExecutive/commit/dd876f3b5043e0fdc26e1fbf2b59a1f2bd22f7db))
* **alerts:** one card per topic for every card, and three card fixes ([#851](https://github.com/ForeactLabs/OpenExecutive/issues/851)) ([b43c1e0](https://github.com/ForeactLabs/OpenExecutive/commit/b43c1e080efd86b235b6ef1e84d4615f3a9080e9))
* **alerts:** run the Executive's own messages through the one-card check ([#855](https://github.com/ForeactLabs/OpenExecutive/issues/855)) ([d0a1fb9](https://github.com/ForeactLabs/OpenExecutive/commit/d0a1fb94b8ec6ad3fa46ac7753cee28ee206ab5d))
* **alerts:** stop skipping cards that have no upstream id as replays ([#854](https://github.com/ForeactLabs/OpenExecutive/issues/854)) ([7480c81](https://github.com/ForeactLabs/OpenExecutive/commit/7480c8111299b830aeea4e74b50989ad522f7e8b))
* **api:** show plain text, not the exception, when a run fails unexpectedly ([#860](https://github.com/ForeactLabs/OpenExecutive/issues/860)) ([0471f93](https://github.com/ForeactLabs/OpenExecutive/commit/0471f93c4c7c74a348fb68e363fc6384088a5cb9))
* **briefing:** stop calling answered mail stuck and drop brief source marks ([#874](https://github.com/ForeactLabs/OpenExecutive/issues/874)) ([9425692](https://github.com/ForeactLabs/OpenExecutive/commit/9425692a5b4995cf07c0d7e27cf3d21b28222aca))
* **email:** say why an unproven teammate email couldn't be verified ([#847](https://github.com/ForeactLabs/OpenExecutive/issues/847)) ([85cf0f2](https://github.com/ForeactLabs/OpenExecutive/commit/85cf0f2e6abbcda6b4cf1ed19d5d42d7713b8042))
* **monitoring:** let a watch's notes set how much a change matters ([#859](https://github.com/ForeactLabs/OpenExecutive/issues/859)) ([ab6ac7b](https://github.com/ForeactLabs/OpenExecutive/commit/ab6ac7b2d28ef751043076a7e607b18274e8aa33))
* **monitoring:** show what a watched page said before and after a change ([#857](https://github.com/ForeactLabs/OpenExecutive/issues/857)) ([8eb46b8](https://github.com/ForeactLabs/OpenExecutive/commit/8eb46b8552338976173e822a83a70958866f51ca))
* **orchestrator:** hold every step on Careful and replace a corrected reply ([#866](https://github.com/ForeactLabs/OpenExecutive/issues/866)) ([96c2ddd](https://github.com/ForeactLabs/OpenExecutive/commit/96c2ddd9d00725a7cf42edfc6d3499d3a7aad586))
* **orchestrator:** let a person's own ask change a workflow from any chat ([#873](https://github.com/ForeactLabs/OpenExecutive/issues/873)) ([266b8ee](https://github.com/ForeactLabs/OpenExecutive/commit/266b8ee16e892c58332b1e9f059da0e2974a68d2))
* **orchestrator:** read long files in parts and never card a step only the turn reads ([#879](https://github.com/ForeactLabs/OpenExecutive/issues/879)) ([ca7aaa9](https://github.com/ForeactLabs/OpenExecutive/commit/ca7aaa9d326858c49bac1e9801b3ef3b72d604c4))
* **orchestrator:** refuse a mail search with a bracket inside quotes ([#872](https://github.com/ForeactLabs/OpenExecutive/issues/872)) ([58ab04a](https://github.com/ForeactLabs/OpenExecutive/commit/58ab04a3a54fe72654ebb030f2ec5ca333039634))
* **today:** show only real work in Done for you and say what approved cards did ([#856](https://github.com/ForeactLabs/OpenExecutive/issues/856)) ([bf69654](https://github.com/ForeactLabs/OpenExecutive/commit/bf6965458064499ad93d366a6c60c0906b2469b0))
* **ui:** show one live line while a chat turn works ([#877](https://github.com/ForeactLabs/OpenExecutive/issues/877)) ([e583411](https://github.com/ForeactLabs/OpenExecutive/commit/e583411fa0765fef52d8d1274375c2b61b6d097d))
* **workflows:** let only the creator or the principal delete a workflow ([#843](https://github.com/ForeactLabs/OpenExecutive/issues/843)) ([7017ca4](https://github.com/ForeactLabs/OpenExecutive/commit/7017ca41d17051228a398a41b17cca5f8e1e205d))

## [0.7.4](https://github.com/SenteLabsAI/OpenExecutive/compare/v0.7.3...v0.7.4) (2026-11-13)


### Added

* **orchestrator:** make Approvals the only gate ([#813](https://github.com/SenteLabsAI/OpenExecutive/issues/813)) ([2525224](https://github.com/SenteLabsAI/OpenExecutive/commit/2525224f50ae204f469c0e452fb87da6ba58acfd))
* **today:** show Home's Done for you rows on What it does ([#825](https://github.com/SenteLabsAI/OpenExecutive/issues/825)) ([fa58c68](https://github.com/SenteLabsAI/OpenExecutive/commit/fa58c68f48f8f7253b76fd571c20d23ee416aa60))
* **workflows:** say what a paused run waits on and stop it on a no ([#826](https://github.com/SenteLabsAI/OpenExecutive/issues/826)) ([d57447f](https://github.com/SenteLabsAI/OpenExecutive/commit/d57447f456aa3dcc1ded8b5b2ee838aebc4767cb))


### Fixed

* **chat:** stop a "no topic" reply from becoming a topic ([#824](https://github.com/SenteLabsAI/OpenExecutive/issues/824)) ([ef51622](https://github.com/SenteLabsAI/OpenExecutive/commit/ef516222ff5cffd5f4ed7d695938722bb071f549))
* **memory:** keep only lasting business figures in What it worked out ([#823](https://github.com/SenteLabsAI/OpenExecutive/issues/823)) ([f76e509](https://github.com/SenteLabsAI/OpenExecutive/commit/f76e5095a7ff0fe10bf994e229b8ea78c384979b))
* **memory:** keep unanswered questions that stand on their own ([#822](https://github.com/SenteLabsAI/OpenExecutive/issues/822)) ([7855a5c](https://github.com/SenteLabsAI/OpenExecutive/commit/7855a5ca827c61781aed2b5926b6b5a37512ac38))
* **orchestrator:** apply your rules to asked steps and answer repeat email once ([#827](https://github.com/SenteLabsAI/OpenExecutive/issues/827)) ([c7bdfd2](https://github.com/SenteLabsAI/OpenExecutive/commit/c7bdfd24789704b1335a5b9b3caf4cae97b0d89a))
* **orchestrator:** route a teammate's watch to them and let the Executive read its activity ([#821](https://github.com/SenteLabsAI/OpenExecutive/issues/821)) ([7f7b547](https://github.com/SenteLabsAI/OpenExecutive/commit/7f7b547a5f3da7eec519e3f13d32215942765fba))
* **providers:** ask a streaming backend for the final usage chunk ([#818](https://github.com/SenteLabsAI/OpenExecutive/issues/818)) ([3ed919a](https://github.com/SenteLabsAI/OpenExecutive/commit/3ed919a231a943de70423fe7bfa45bdd00595d72))
* **ui:** ignore the Enter that ends an IME composition ([#820](https://github.com/SenteLabsAI/OpenExecutive/issues/820)) ([88ba54b](https://github.com/SenteLabsAI/OpenExecutive/commit/88ba54b83bb0095d60c49d31021ad84e6bd2d336))
* **ui:** keep the sign-in callbackUrl on this site ([#815](https://github.com/SenteLabsAI/OpenExecutive/issues/815)) ([d35a762](https://github.com/SenteLabsAI/OpenExecutive/commit/d35a762ea52560aaf8c94ee52a3d9da09e022682))
* **ui:** say only what needs you in Home's summary line ([#814](https://github.com/SenteLabsAI/OpenExecutive/issues/814)) ([ac9856f](https://github.com/SenteLabsAI/OpenExecutive/commit/ac9856fe87f77dadf2d919348560c3b4f47e6260))
* **workflows:** start a workflow from Run in one tap ([#828](https://github.com/SenteLabsAI/OpenExecutive/issues/828)) ([a832616](https://github.com/SenteLabsAI/OpenExecutive/commit/a8326167b5814248250c4e328d38cfd47de8f7fd))

## [0.7.3](https://github.com/SenteLabsAI/OpenExecutive/compare/v0.7.2...v0.7.3) (2026-11-12)


### Added

* **integrations:** add Approve and Skip buttons to Google Chat cards ([#806](https://github.com/SenteLabsAI/OpenExecutive/issues/806)) ([9f0c9dc](https://github.com/SenteLabsAI/OpenExecutive/commit/9f0c9dccd1d6d38318920e4cee1115fa03bbb062))
* **ui:** give email cards one set of buttons and answer questions on them ([#811](https://github.com/SenteLabsAI/OpenExecutive/issues/811)) ([33073d0](https://github.com/SenteLabsAI/OpenExecutive/commit/33073d0d5e98346e710e2c739070a114d9bfa701))


### Fixed

* **delegation:** reply in the thread to whoever they ask, on the waiting card when there is one ([#810](https://github.com/SenteLabsAI/OpenExecutive/issues/810)) ([5df30ac](https://github.com/SenteLabsAI/OpenExecutive/commit/5df30ac61682ec0df81eab67efd48be67721bba4))
* **integrations:** check a Google Chat tap before its buttons come off ([#808](https://github.com/SenteLabsAI/OpenExecutive/issues/808)) ([6639fd5](https://github.com/SenteLabsAI/OpenExecutive/commit/6639fd5fa78820a54cfe3079413549fec2ffd7f6))
* **integrations:** move Google Workspace MCP to 2.4.2 ([#812](https://github.com/SenteLabsAI/OpenExecutive/issues/812)) ([95ebc8e](https://github.com/SenteLabsAI/OpenExecutive/commit/95ebc8e2067ca193dce43d8b546e45257dd2f3d0))

## [0.7.2](https://github.com/SenteLabsAI/OpenExecutive/compare/v0.7.1...v0.7.2) (2026-11-11)


### Added

* **integrations:** treat a Google Chat sender on People as signed in ([#805](https://github.com/SenteLabsAI/OpenExecutive/issues/805)) ([c2a4e41](https://github.com/SenteLabsAI/OpenExecutive/commit/c2a4e41dff98b67dc1baf25eb4f9f1813f516d2b))


### Fixed

* **chat:** log a timed-out suggestion call as a warning ([#798](https://github.com/SenteLabsAI/OpenExecutive/issues/798)) ([e87b0ff](https://github.com/SenteLabsAI/OpenExecutive/commit/e87b0ffa85e62c78fc155ebcf45b5530633109f6))
* **chat:** put held steps on one Approve card and keep draft files ([#803](https://github.com/SenteLabsAI/OpenExecutive/issues/803)) ([80d3889](https://github.com/SenteLabsAI/OpenExecutive/commit/80d3889f7e16f893db0c9d479503765fce915f8a))
* **ui:** stop forwarding the browser's accept-encoding to the API ([#804](https://github.com/SenteLabsAI/OpenExecutive/issues/804)) ([21b6e50](https://github.com/SenteLabsAI/OpenExecutive/commit/21b6e507356a60956f5447dd272ba0f64908367f))
* **ui:** stop the chat mic repeating words and sounds on Android ([#800](https://github.com/SenteLabsAI/OpenExecutive/issues/800)) ([6c75c17](https://github.com/SenteLabsAI/OpenExecutive/commit/6c75c177bba80924b76663051230646b33e0859c))

## [0.7.1](https://github.com/SenteLabsAI/OpenExecutive/compare/v0.7.0...v0.7.1) (2026-11-10)


### Added

* **briefing:** say why a document's card is there ([#775](https://github.com/SenteLabsAI/OpenExecutive/issues/775)) ([29f903d](https://github.com/SenteLabsAI/OpenExecutive/commit/29f903df75c0c4e55dbe0430dff7618420d2954a))
* **briefing:** show watch suggestions in Needs you ([#772](https://github.com/SenteLabsAI/OpenExecutive/issues/772)) ([a370704](https://github.com/SenteLabsAI/OpenExecutive/commit/a3707047643e7e27372e79c4f5181d3093c38d11))
* **briefing:** show what As me did, and what it is watching, on Home ([#779](https://github.com/SenteLabsAI/OpenExecutive/issues/779)) ([5bcea3c](https://github.com/SenteLabsAI/OpenExecutive/commit/5bcea3cb436b8ad9ca1aebc50af0d418a67965ee))
* **delegate:** one page with In training above Approvals on both sides ([#756](https://github.com/SenteLabsAI/OpenExecutive/issues/756)) ([4100002](https://github.com/SenteLabsAI/OpenExecutive/commit/4100002ec0051e44b4f1880cd460787e2581446b))
* **delegation:** do what an email asks before its reply card shows ([#762](https://github.com/SenteLabsAI/OpenExecutive/issues/762)) ([ab58090](https://github.com/SenteLabsAI/OpenExecutive/commit/ab58090fe5ea82074d2527a55025fa74c705b52e))
* **delegation:** put the mailbox in How far it goes as you and send only settled replies ([#777](https://github.com/SenteLabsAI/OpenExecutive/issues/777)) ([5fb9818](https://github.com/SenteLabsAI/OpenExecutive/commit/5fb9818fac3eb7fae9d8965644082c3d03cf4c86))
* **documents:** search documents and share one by link ([#789](https://github.com/SenteLabsAI/OpenExecutive/issues/789)) ([93d51bb](https://github.com/SenteLabsAI/OpenExecutive/commit/93d51bbdbd26e64b6059dc66443e1fc786d765e6))
* **goals:** add a Done status for finished goals ([#781](https://github.com/SenteLabsAI/OpenExecutive/issues/781)) ([b76cca2](https://github.com/SenteLabsAI/OpenExecutive/commit/b76cca2b1bd07d1f079000dfcb1146c01ae3aabb))
* **knowledge:** list the questions no document could answer ([#787](https://github.com/SenteLabsAI/OpenExecutive/issues/787)) ([1de4802](https://github.com/SenteLabsAI/OpenExecutive/commit/1de480289828a6ba3ff9dff1f6944136a812d755))
* **memory:** answer every peer-memory use from our own memory ([#751](https://github.com/SenteLabsAI/OpenExecutive/issues/751)) ([5da5526](https://github.com/SenteLabsAI/OpenExecutive/commit/5da55260ba5e70dd6494feb065a509db1e2785a6))
* **memory:** show what Learning got right, not what fell short ([#748](https://github.com/SenteLabsAI/OpenExecutive/issues/748)) ([1320984](https://github.com/SenteLabsAI/OpenExecutive/commit/13209846a82171c47436478c87ca03256aaee1c9))
* **memory:** use lessons and taught facts everywhere and show where each lesson was used ([#783](https://github.com/SenteLabsAI/OpenExecutive/issues/783)) ([6085be7](https://github.com/SenteLabsAI/OpenExecutive/commit/6085be7c63f192b531bd41cffaaf8df82d0fdcb6))
* **monitoring:** make each watch say what it does and tell you whenever its trigger is met ([#782](https://github.com/SenteLabsAI/OpenExecutive/issues/782)) ([9b013b2](https://github.com/SenteLabsAI/OpenExecutive/commit/9b013b2d45fe58d5eacee864430bd4919b4acc77))
* **orchestrator:** let Your rules say what goes on its own, not only what waits ([#761](https://github.com/SenteLabsAI/OpenExecutive/issues/761)) ([3f1a3ae](https://github.com/SenteLabsAI/OpenExecutive/commit/3f1a3aeef4415eae2f1728677e5bca347f69f789))
* **org:** show what was done for each goal and suggest reply habits ([#792](https://github.com/SenteLabsAI/OpenExecutive/issues/792)) ([52e9e12](https://github.com/SenteLabsAI/OpenExecutive/commit/52e9e1241e754f20bb52ed170867f237ebed27b8))
* **personas:** remove the named-executive voices ([#735](https://github.com/SenteLabsAI/OpenExecutive/issues/735)) ([476a163](https://github.com/SenteLabsAI/OpenExecutive/commit/476a1639a881e0bcc319c669e936e4bf9bfb4a99))
* **ui:** add a Tasks page with statuses, notes, editing and reopen ([#741](https://github.com/SenteLabsAI/OpenExecutive/issues/741)) ([7508a2c](https://github.com/SenteLabsAI/OpenExecutive/commit/7508a2c1f0d9dc007ba6adfabcb70c697779f0c1)), closes [#621](https://github.com/SenteLabsAI/OpenExecutive/issues/621)
* **ui:** add an Approvals picker to the sidebar ([#742](https://github.com/SenteLabsAI/OpenExecutive/issues/742)) ([c03f998](https://github.com/SenteLabsAI/OpenExecutive/commit/c03f998eede8969882cec6a26c2da1c178adebe3))
* **ui:** add Send, See draft and Delete to draft rows in Needs you ([#736](https://github.com/SenteLabsAI/OpenExecutive/issues/736)) ([e7435b4](https://github.com/SenteLabsAI/OpenExecutive/commit/e7435b431817f5c5331972f193a7d6044ca06b9e))
* **ui:** call the two ways it works As you and As me everywhere ([#773](https://github.com/SenteLabsAI/OpenExecutive/issues/773)) ([d0e1a51](https://github.com/SenteLabsAI/OpenExecutive/commit/d0e1a51c4de19499c935611b20eebf1d0545d73f))
* **ui:** give every Home card the same top row and Dismiss ([#776](https://github.com/SenteLabsAI/OpenExecutive/issues/776)) ([1b9650c](https://github.com/SenteLabsAI/OpenExecutive/commit/1b9650c2d8419853f9dcf1dd014b022c346fdd38))
* **ui:** give In training its own card on the As you tab ([#796](https://github.com/SenteLabsAI/OpenExecutive/issues/796)) ([e9907fd](https://github.com/SenteLabsAI/OpenExecutive/commit/e9907fd4c98d7632c9d6e4ccbc68dc6caea8f53f))
* **ui:** play a tone on the chat mic and show words while talking ([#795](https://github.com/SenteLabsAI/OpenExecutive/issues/795)) ([8979ff3](https://github.com/SenteLabsAI/OpenExecutive/commit/8979ff30b149511dd5725ff243ff0da3d8f6aef7))
* **ui:** put As you and As me side by side on Delegate ([#757](https://github.com/SenteLabsAI/OpenExecutive/issues/757)) ([1237fea](https://github.com/SenteLabsAI/OpenExecutive/commit/1237feab364a2f29b88a3ac66f057483843f6d7e))
* **ui:** put Delegate in three tabs, with How I write in Your mailbox ([#760](https://github.com/SenteLabsAI/OpenExecutive/issues/760)) ([2d5ff0c](https://github.com/SenteLabsAI/OpenExecutive/commit/2d5ff0c7500dcf70399cb996a26b54ba1aa8cc26))
* **ui:** put documents first on the Knowledge page ([#750](https://github.com/SenteLabsAI/OpenExecutive/issues/750)) ([9080dba](https://github.com/SenteLabsAI/OpenExecutive/commit/9080dba599e516934850433a0ae8ef9399e4b612))
* **ui:** show a workflow's tools once, grouped by app, on its review card ([#749](https://github.com/SenteLabsAI/OpenExecutive/issues/749)) ([76d2407](https://github.com/SenteLabsAI/OpenExecutive/commit/76d2407551520f9c9d602fd2fe54926ac0318a00))
* **ui:** show the open chat's title in the top bar ([#793](https://github.com/SenteLabsAI/OpenExecutive/issues/793)) ([b54e304](https://github.com/SenteLabsAI/OpenExecutive/commit/b54e304f5e44697efe8d2cc8d861a99d0d467d54))
* **ui:** show what Approvals did and offer to let repeat approvals go on their own ([#780](https://github.com/SenteLabsAI/OpenExecutive/issues/780)) ([e53f7f3](https://github.com/SenteLabsAI/OpenExecutive/commit/e53f7f38e9fb3251874e5838ae2286da4d53930c))
* **ui:** tidy the Documents page into plain groups ([#771](https://github.com/SenteLabsAI/OpenExecutive/issues/771)) ([97a59b0](https://github.com/SenteLabsAI/OpenExecutive/commit/97a59b060f6c8b53d120fd9f11cc61a7a3777b14))
* **workflows:** add Stop run and loop protection for workflow steps ([#752](https://github.com/SenteLabsAI/OpenExecutive/issues/752)) ([3692ac6](https://github.com/SenteLabsAI/OpenExecutive/commit/3692ac649c6c1bb162697c4c234d9ec56c09d241))
* **workflows:** let a step's tool wait for an OK or for what it needs ([#745](https://github.com/SenteLabsAI/OpenExecutive/issues/745)) ([fe622bc](https://github.com/SenteLabsAI/OpenExecutive/commit/fe622bc7bcafd06909d904c5953abf9c0a3a7d14))
* **workflows:** offer to schedule an ask made on three days ([#788](https://github.com/SenteLabsAI/OpenExecutive/issues/788)) ([46f3ee2](https://github.com/SenteLabsAI/OpenExecutive/commit/46f3ee2387e208702c4956073f5dbc0940b731a0))


### Fixed

* **briefing:** add a standing job under one write lock and keep app text out of Done for you ([#785](https://github.com/SenteLabsAI/OpenExecutive/issues/785)) ([c3767f2](https://github.com/SenteLabsAI/OpenExecutive/commit/c3767f2021df941982caca6f2ca5928157e6d1b0))
* **briefing:** let an email reply to a brief see what it said ([#790](https://github.com/SenteLabsAI/OpenExecutive/issues/790)) ([56cba09](https://github.com/SenteLabsAI/OpenExecutive/commit/56cba09bca7580a59deec72f1b14025aa496cba0))
* **briefing:** make Stop safe to send twice and read who answered in one query ([#786](https://github.com/SenteLabsAI/OpenExecutive/issues/786)) ([103a555](https://github.com/SenteLabsAI/OpenExecutive/commit/103a5558e1a566657865655c81a9393677782d30))
* **briefing:** skip the end-of-day digest on a quiet day and name every open item ([#755](https://github.com/SenteLabsAI/OpenExecutive/issues/755)) ([3054ca3](https://github.com/SenteLabsAI/OpenExecutive/commit/3054ca3a6153de6d6fc31e85f25d7c4b7547bc16))
* **chat:** name the card on the alert chip and ask the person in the chat directly ([#740](https://github.com/SenteLabsAI/OpenExecutive/issues/740)) ([7562d54](https://github.com/SenteLabsAI/OpenExecutive/commit/7562d54d3339a124bad1f7e57fa5b17640b3b148))
* **delegation:** refuse a chat draft edit the mailbox didn't save ([#797](https://github.com/SenteLabsAI/OpenExecutive/issues/797)) ([1d922ff](https://github.com/SenteLabsAI/OpenExecutive/commit/1d922ff67e583ba02e24406bb3e618aeef4e480a))
* **delegation:** stop reading an email address as a link ([#763](https://github.com/SenteLabsAI/OpenExecutive/issues/763)) ([f768267](https://github.com/SenteLabsAI/OpenExecutive/commit/f7682672460ff264cf82a2c6d23542662a89bb10))
* **goals:** leave done goals out of the first-week brief ([#791](https://github.com/SenteLabsAI/OpenExecutive/issues/791)) ([1bcf6fa](https://github.com/SenteLabsAI/OpenExecutive/commit/1bcf6fa6bdf76f8e5db3ad205012ca654ee3a98c))
* **goals:** only the principal reopens a done goal from chat ([#784](https://github.com/SenteLabsAI/OpenExecutive/issues/784)) ([425c1c5](https://github.com/SenteLabsAI/OpenExecutive/commit/425c1c500cf52742a87a46ea5d3d52d3ee9d4ac6))
* **goals:** say "not checked yet" for a goal no review has looked at ([#770](https://github.com/SenteLabsAI/OpenExecutive/issues/770)) ([f76e6cb](https://github.com/SenteLabsAI/OpenExecutive/commit/f76e6cbfd71a56bf6b238fa19094c08b248f44da))
* **memory:** keep one figure per thing and only what the person said ([#734](https://github.com/SenteLabsAI/OpenExecutive/issues/734)) ([b7daf08](https://github.com/SenteLabsAI/OpenExecutive/commit/b7daf0837cd988e3d5fa386ace2e52c15380956c))
* **monitoring:** decline watch suggestions when their card is dismissed ([#758](https://github.com/SenteLabsAI/OpenExecutive/issues/758)) ([4d7aa80](https://github.com/SenteLabsAI/OpenExecutive/commit/4d7aa801ea876df964faf1040f80cf7f3042d8d4))
* **monitoring:** list watch suggestions in plain words on their card ([#754](https://github.com/SenteLabsAI/OpenExecutive/issues/754)) ([2ac4a84](https://github.com/SenteLabsAI/OpenExecutive/commit/2ac4a84e4392e201722e974451f909e00ad1f4ba))
* **orchestrator:** keep a turn going when a round has nothing to answer ([#744](https://github.com/SenteLabsAI/OpenExecutive/issues/744)) ([bf233cc](https://github.com/SenteLabsAI/OpenExecutive/commit/bf233cc4e908418cf8de13217abd24fdfbdba12a))
* **orchestrator:** let Approvals be the one check on what the Executive does ([#733](https://github.com/SenteLabsAI/OpenExecutive/issues/733)) ([8bff707](https://github.com/SenteLabsAI/OpenExecutive/commit/8bff70778dd0573926ec46487d14fc8c87ff9b9b))
* **orchestrator:** make training cards say who, where and the whole message ([#767](https://github.com/SenteLabsAI/OpenExecutive/issues/767)) ([9aea4ee](https://github.com/SenteLabsAI/OpenExecutive/commit/9aea4eee3593886b9a6d119c3a37b32226ab6b98))
* **people:** log a refused roster write as a warning, not an error ([#794](https://github.com/SenteLabsAI/OpenExecutive/issues/794)) ([0246cde](https://github.com/SenteLabsAI/OpenExecutive/commit/0246cdedf6b28120765c5fe0e4ae79d726506c6e))
* **tasks:** refuse to reopen a task for an archived owner or one at the cap ([#743](https://github.com/SenteLabsAI/OpenExecutive/issues/743)) ([70e9c5e](https://github.com/SenteLabsAI/OpenExecutive/commit/70e9c5e759585a551b9f4e18e108ec6ff6c1f8e7))
* **ui:** fit tab rows and the department header to a phone screen ([#746](https://github.com/SenteLabsAI/OpenExecutive/issues/746)) ([097e086](https://github.com/SenteLabsAI/OpenExecutive/commit/097e086db24c6fb42555650803436fb6d86371fe))
* **ui:** fix stale copy and pointers in settings, people and activity ([#769](https://github.com/SenteLabsAI/OpenExecutive/issues/769)) ([f11e100](https://github.com/SenteLabsAI/OpenExecutive/commit/f11e1005582b395d1de3322712dc54e53d2d8bda))
* **ui:** give watches the Executive added a readable title ([#778](https://github.com/SenteLabsAI/OpenExecutive/issues/778)) ([59435c1](https://github.com/SenteLabsAI/OpenExecutive/commit/59435c180b21a7d0421f3e46765adc2f65d33577))
* **ui:** make Home's bottom line read on its own and call open loops tasks ([#739](https://github.com/SenteLabsAI/OpenExecutive/issues/739)) ([c4e270b](https://github.com/SenteLabsAI/OpenExecutive/commit/c4e270bc5140f9b5e94acffddb8629bca174881d))
* **ui:** say the account owner resumes the Executive ([#774](https://github.com/SenteLabsAI/OpenExecutive/issues/774)) ([953a70b](https://github.com/SenteLabsAI/OpenExecutive/commit/953a70b412f4fcbd9d557d7db46bb9090de1c3a0))
* **ui:** say what the Watch list does in plain words ([#768](https://github.com/SenteLabsAI/OpenExecutive/issues/768)) ([69225f2](https://github.com/SenteLabsAI/OpenExecutive/commit/69225f21b08a16993edc954f10f53718991f2bfe))
* **ui:** stop the page scrolling behind the shell on phones ([#759](https://github.com/SenteLabsAI/OpenExecutive/issues/759)) ([90cc47f](https://github.com/SenteLabsAI/OpenExecutive/commit/90cc47f5226f4c8a89dc90a23e401032279d01ad))
* **workflows:** keep working notes out of the research write-up ([#738](https://github.com/SenteLabsAI/OpenExecutive/issues/738)) ([3900230](https://github.com/SenteLabsAI/OpenExecutive/commit/39002303bbc161b574fe58ff56979e010fd54a63))


### Changed

* **chat:** leave the built-in playbooks out of the Executive's own turns ([#747](https://github.com/SenteLabsAI/OpenExecutive/issues/747)) ([0b0f571](https://github.com/SenteLabsAI/OpenExecutive/commit/0b0f57150855e725c63fc8e74b770eb0d61e0d7f))

## [0.7.0](https://github.com/SenteLabsAI/OpenExecutive/compare/v0.6.9...v0.7.0) (2026-11-07)


### Added

* **alerts:** let a card ask for an answer, a pick, an OK, or nothing ([#718](https://github.com/SenteLabsAI/OpenExecutive/issues/718)) ([12bc909](https://github.com/SenteLabsAI/OpenExecutive/commit/12bc90952c9baacd44bef483cd6c8fe7a138f9fe))
* **briefing:** fold old Needs you cards and group a request's approvals ([#709](https://github.com/SenteLabsAI/OpenExecutive/issues/709)) ([5f87e70](https://github.com/SenteLabsAI/OpenExecutive/commit/5f87e70f6a3363cbcd0b59dc826b99c23cbc889a))
* **briefing:** show Home as Needs you and Done for you, each item once ([#710](https://github.com/SenteLabsAI/OpenExecutive/issues/710)) ([8194ba5](https://github.com/SenteLabsAI/OpenExecutive/commit/8194ba5a2f3230c99e8ae114e67a1fedb419b985))
* **briefing:** show Right now as a plain list of what's waiting ([#708](https://github.com/SenteLabsAI/OpenExecutive/issues/708)) ([a0824c3](https://github.com/SenteLabsAI/OpenExecutive/commit/a0824c3163caf2f77b2995805bed162a3e1153f4))
* **chat:** answer Needs you cards by saying yes, no or an answer ([#722](https://github.com/SenteLabsAI/OpenExecutive/issues/722)) ([9ed0447](https://github.com/SenteLabsAI/OpenExecutive/commit/9ed0447febd7b5ad389e19473ee7be156e7e5d76))
* **chat:** change an email draft on its chat card in place ([#704](https://github.com/SenteLabsAI/OpenExecutive/issues/704)) ([16910ca](https://github.com/SenteLabsAI/OpenExecutive/commit/16910cad9f67688c38e041bb4098453515429a56))
* **memory:** keep decisions as standing facts and stop extracting advice ([5ea6ad5](https://github.com/SenteLabsAI/OpenExecutive/commit/5ea6ad59ab63e8d5125fb288e236a5abc4fc5c6a))
* **memory:** keep the figures it works out, with source and date ([#697](https://github.com/SenteLabsAI/OpenExecutive/issues/697)) ([49e75c8](https://github.com/SenteLabsAI/OpenExecutive/commit/49e75c80af4e5a0b6fb5efc91335f4046c537d99))
* **memory:** let lessons learn from what people actually say ([#693](https://github.com/SenteLabsAI/OpenExecutive/issues/693)) ([9a32ae5](https://github.com/SenteLabsAI/OpenExecutive/commit/9a32ae52f53233dc56e98ec122842d9871607d2d))
* **memory:** let mail chats teach the owner's own memory ([#695](https://github.com/SenteLabsAI/OpenExecutive/issues/695)) ([71f2d6f](https://github.com/SenteLabsAI/OpenExecutive/commit/71f2d6fe304f3e3d246a94e92a3edae25e03deed))
* **memory:** let people edit or remove what it keeps about them ([#700](https://github.com/SenteLabsAI/OpenExecutive/issues/700)) ([40c918c](https://github.com/SenteLabsAI/OpenExecutive/commit/40c918c4336770564d8c7d1f88b7cbc8231b7f7f))
* **memory:** show when memory changes, with Undo ([#705](https://github.com/SenteLabsAI/OpenExecutive/issues/705)) ([3c07b75](https://github.com/SenteLabsAI/OpenExecutive/commit/3c07b75b4fcee2992c6e6348a6d8b102261bfcc3))
* **memory:** sort standing facts by the question and date the old ones ([#698](https://github.com/SenteLabsAI/OpenExecutive/issues/698)) ([5892d79](https://github.com/SenteLabsAI/OpenExecutive/commit/5892d798e6d6fcbc895ce6603420adadda08a49b))
* **monitoring:** make watches report real changes and watch for awaited email ([#703](https://github.com/SenteLabsAI/OpenExecutive/issues/703)) ([05b8e3e](https://github.com/SenteLabsAI/OpenExecutive/commit/05b8e3e1db517c280b82cafa62da31426d2d883b))
* **orchestrator:** make Approvals the one gate on every channel ([#706](https://github.com/SenteLabsAI/OpenExecutive/issues/706)) ([e8919b3](https://github.com/SenteLabsAI/OpenExecutive/commit/e8919b3127289d04cae6ed4407e3a028c497db2f))
* **ui:** put a Settings menu beside every Settings page ([#732](https://github.com/SenteLabsAI/OpenExecutive/issues/732)) ([e7feb67](https://github.com/SenteLabsAI/OpenExecutive/commit/e7feb67fd1a220c579cb04426dbb3022316fd48f))
* **ui:** replace Pulse with one Memory page ([#702](https://github.com/SenteLabsAI/OpenExecutive/issues/702)) ([2310dd1](https://github.com/SenteLabsAI/OpenExecutive/commit/2310dd1714711b8c58b6ecf2ad470c47a605f6f9))
* **ui:** show a long chat turn as one live line ([#727](https://github.com/SenteLabsAI/OpenExecutive/issues/727)) ([bd1c5db](https://github.com/SenteLabsAI/OpenExecutive/commit/bd1c5dbd4097d55c9b7a27eefcd2c85b3a8e9f72))
* **ui:** show a spinning ring instead of Loading text ([#730](https://github.com/SenteLabsAI/OpenExecutive/issues/730)) ([e4b7936](https://github.com/SenteLabsAI/OpenExecutive/commit/e4b7936637c4f7562e8c0a09d64b0bef0f7877de))


### Fixed

* **alerts:** give each of a sender's asks its own card and drop reads from Done for you ([#721](https://github.com/SenteLabsAI/OpenExecutive/issues/721)) ([3b6073d](https://github.com/SenteLabsAI/OpenExecutive/commit/3b6073d9c2cbaf8a8c0a563d6e3a208a02c1c1b5))
* **approvals:** show held steps in plain words, never a file's bytes ([#714](https://github.com/SenteLabsAI/OpenExecutive/issues/714)) ([7480efc](https://github.com/SenteLabsAI/OpenExecutive/commit/7480efcb24cbf110f95bf31b6d02a74db5545395))
* **briefing:** name cards by what they are, never by their number ([#726](https://github.com/SenteLabsAI/OpenExecutive/issues/726)) ([faaeb5f](https://github.com/SenteLabsAI/OpenExecutive/commit/faaeb5f2cc92a1d1247553a46acaf5f677a851d7))
* **briefing:** open See in place, drop your own reminders, one card per email sender ([#711](https://github.com/SenteLabsAI/OpenExecutive/issues/711)) ([aa71d2d](https://github.com/SenteLabsAI/OpenExecutive/commit/aa71d2d23adfa96f4db36d6c8408cecb6e1c7e9a))
* **chat:** give long filing turns room to finish ([#696](https://github.com/SenteLabsAI/OpenExecutive/issues/696)) ([11ccd76](https://github.com/SenteLabsAI/OpenExecutive/commit/11ccd7686cbf2968cccec0ce70ecd2fad0ab3c85))
* **chat:** show an approved card's running turn when Watch opens its chat ([#725](https://github.com/SenteLabsAI/OpenExecutive/issues/725)) ([8dd818a](https://github.com/SenteLabsAI/OpenExecutive/commit/8dd818a7f62485a8b0a33a460872c4cda06ac60e))
* **chat:** stop stalls after a go, on a redraft and on a broken mailbox sign-in ([#699](https://github.com/SenteLabsAI/OpenExecutive/issues/699)) ([3a5d9e2](https://github.com/SenteLabsAI/OpenExecutive/commit/3a5d9e2df72552f4d352072b2d5f524ab2d50d94))
* **email:** remember sends to a person across threads and retry an empty sender check ([#729](https://github.com/SenteLabsAI/OpenExecutive/issues/729)) ([cb54e87](https://github.com/SenteLabsAI/OpenExecutive/commit/cb54e870931d9b1817d85494909eef429ccf6295))
* **email:** search on what the sender wrote and show a source's earlier answers on the thread ([#715](https://github.com/SenteLabsAI/OpenExecutive/issues/715)) ([ce8399d](https://github.com/SenteLabsAI/OpenExecutive/commit/ce8399dfb92224313e90bdc8bce7d8c7fa3c30ec))
* **integrations:** carry the message a chat reply answers into the turn ([#707](https://github.com/SenteLabsAI/OpenExecutive/issues/707)) ([cf26fd0](https://github.com/SenteLabsAI/OpenExecutive/commit/cf26fd0fbaef7599e2b51cb468e732cc7d93332e))
* **integrations:** skip placeholder inbox mail and keep Google Chat history ([#728](https://github.com/SenteLabsAI/OpenExecutive/issues/728)) ([28f0eea](https://github.com/SenteLabsAI/OpenExecutive/commit/28f0eea23e3abc8466eadc13f4d9a7dacb668c8c))
* **orchestrator:** check only outside words and point an empty tool search to the groups ([#713](https://github.com/SenteLabsAI/OpenExecutive/issues/713)) ([57da585](https://github.com/SenteLabsAI/OpenExecutive/commit/57da5853bce7aa9fa0fe8630c978a6979e2dd5ee))
* **orchestrator:** rewrite a collected reply after the claim check instead of adding a correction ([#717](https://github.com/SenteLabsAI/OpenExecutive/issues/717)) ([6586684](https://github.com/SenteLabsAI/OpenExecutive/commit/658668473c7a34a4d56ee66378456b40303bae45))
* **people:** ask which person is meant when two share a name ([#724](https://github.com/SenteLabsAI/OpenExecutive/issues/724)) ([7fbeff9](https://github.com/SenteLabsAI/OpenExecutive/commit/7fbeff93dbe6d17501f76b8743dd845b528bce8b))
* **people:** end a contact's note on a whole sentence ([#723](https://github.com/SenteLabsAI/OpenExecutive/issues/723)) ([0b30608](https://github.com/SenteLabsAI/OpenExecutive/commit/0b30608a2f37f3c17e612424ebfd72def8904df4))
* **today:** name who and what an email it sent on its own went to ([#716](https://github.com/SenteLabsAI/OpenExecutive/issues/716)) ([7452180](https://github.com/SenteLabsAI/OpenExecutive/commit/74521801d5174514c075b1bf6b4b4fa382553f98))
* **ui:** offer This is me only while nobody is the principal ([#720](https://github.com/SenteLabsAI/OpenExecutive/issues/720)) ([98bc38e](https://github.com/SenteLabsAI/OpenExecutive/commit/98bc38e86d34c0f1ce90ad7632fbc0ab6a664136))
* **ui:** show a teammate only their own getting-started rows ([#719](https://github.com/SenteLabsAI/OpenExecutive/issues/719)) ([d5fd8ed](https://github.com/SenteLabsAI/OpenExecutive/commit/d5fd8edc683dc7f0ac8dfbf8e70063e346bd5645))
* **ui:** show Google's account picker and survive a repeated sign-in parameter ([#731](https://github.com/SenteLabsAI/OpenExecutive/issues/731)) ([a47d5b9](https://github.com/SenteLabsAI/OpenExecutive/commit/a47d5b968de33a7a275d9f930f71ad3d761da2bc))

## [0.6.9](https://github.com/SenteLabsAI/OpenExecutive/compare/v0.6.8...v0.6.9) (2026-11-03)


### Added

* **chat:** show a long turn's plan up front ([#680](https://github.com/SenteLabsAI/OpenExecutive/issues/680)) ([a1f81d2](https://github.com/SenteLabsAI/OpenExecutive/commit/a1f81d233b40ab1f6ce51cc769de25e942b1af20))
* **chat:** show a long turn's steps with Stop and I'll finish it ([#677](https://github.com/SenteLabsAI/OpenExecutive/issues/677)) ([5168b28](https://github.com/SenteLabsAI/OpenExecutive/commit/5168b28bbfc46ebc25e295b2a7a8ab58987ed808))
* **chat:** show what a long turn is doing and has found, not a step list ([#688](https://github.com/SenteLabsAI/OpenExecutive/issues/688)) ([aa62c5e](https://github.com/SenteLabsAI/OpenExecutive/commit/aa62c5e15ba58d06eee557531a42bb6ce5f44d03))
* **delegation:** send tables in Act as me drafts as real HTML tables ([#670](https://github.com/SenteLabsAI/OpenExecutive/issues/670)) ([dad574e](https://github.com/SenteLabsAI/OpenExecutive/commit/dad574e6782f57b333ee82411ed80212b20752b5))
* **integrations:** ask on a card before saving into a Drive folder shared outside the team ([#672](https://github.com/SenteLabsAI/OpenExecutive/issues/672)) ([c047872](https://github.com/SenteLabsAI/OpenExecutive/commit/c0478724189edeed66f59b19e3834bc087167dcf))
* **people:** add search, sort and a Changes tab to the People page ([#674](https://github.com/SenteLabsAI/OpenExecutive/issues/674)) ([48ab97d](https://github.com/SenteLabsAI/OpenExecutive/commit/48ab97daf1c91dd554eaa830a6dbf285aec30e75))


### Fixed

* **briefing:** keep Right now points stable and lead with the next step ([#687](https://github.com/SenteLabsAI/OpenExecutive/issues/687)) ([f246fb3](https://github.com/SenteLabsAI/OpenExecutive/commit/f246fb3ba42342281aba0694efb97aa672bf8c2e))
* **chat:** drop chips for failed tools and false flags on calendar notices ([#676](https://github.com/SenteLabsAI/OpenExecutive/issues/676)) ([f719147](https://github.com/SenteLabsAI/OpenExecutive/commit/f71914763198dbcb4bf98501b5aad386bc4f41db))
* **chat:** show a content flag only as the reason for a held step ([#682](https://github.com/SenteLabsAI/OpenExecutive/issues/682)) ([f50cca4](https://github.com/SenteLabsAI/OpenExecutive/commit/f50cca4b760c9d7857de2f376899913f0f47b4e3))
* **chat:** stop flagging the past-chat search's own words as email instructions ([#671](https://github.com/SenteLabsAI/OpenExecutive/issues/671)) ([1530e0c](https://github.com/SenteLabsAI/OpenExecutive/commit/1530e0cf40faa01507a31ba2a337f298fce76e40))
* **files:** save into company folders shared with partners without a file word ([#686](https://github.com/SenteLabsAI/OpenExecutive/issues/686)) ([ec4d27a](https://github.com/SenteLabsAI/OpenExecutive/commit/ec4d27a0d0b78072132cf327ad364710012e0edf))
* **integrations:** let Excel and CSV files save to Drive as files ([#690](https://github.com/SenteLabsAI/OpenExecutive/issues/690)) ([ac62dc2](https://github.com/SenteLabsAI/OpenExecutive/commit/ac62dc2d41eedb47ab896db05ecc0a3d88e44e99))
* **knowledge:** drop stale chunks on re-upload and read Word tables ([#678](https://github.com/SenteLabsAI/OpenExecutive/issues/678)) ([8a9d96f](https://github.com/SenteLabsAI/OpenExecutive/commit/8a9d96ff019f29f061c92f7bb8651700eb94183f))
* **orchestrator:** answer from what the turn has when it runs out of steps ([#689](https://github.com/SenteLabsAI/OpenExecutive/issues/689)) ([36acbe5](https://github.com/SenteLabsAI/OpenExecutive/commit/36acbe5698ba3959aa223bb227443b55513a64db))
* **people:** check People first when asked how to reach someone ([#673](https://github.com/SenteLabsAI/OpenExecutive/issues/673)) ([02b865b](https://github.com/SenteLabsAI/OpenExecutive/commit/02b865bf2a61539773ad54bcb06041c5b1be26d0))
* **people:** read contact signatures before the sent-mail pass ([#666](https://github.com/SenteLabsAI/OpenExecutive/issues/666)) ([337e021](https://github.com/SenteLabsAI/OpenExecutive/commit/337e02188d5e5751fe7e894f1ba887d4b0da8b0e))
* **ui:** move each sent message to the top of the chat ([#679](https://github.com/SenteLabsAI/OpenExecutive/issues/679)) ([dfbf00f](https://github.com/SenteLabsAI/OpenExecutive/commit/dfbf00f2499f2d397dd60f9a12afabcb310c2c51))
* **ui:** stop Home saying nothing needs you twice ([#681](https://github.com/SenteLabsAI/OpenExecutive/issues/681)) ([02fc26c](https://github.com/SenteLabsAI/OpenExecutive/commit/02fc26c570ddae9a365de50fd542540023e61204))

## [0.6.8](https://github.com/SenteLabsAI/OpenExecutive/compare/v0.6.7...v0.6.8) (2026-10-30)


### Added

* **briefing:** dismiss a Right now point and drop mail whose sender you wrote to ([#665](https://github.com/SenteLabsAI/OpenExecutive/issues/665)) ([24e577b](https://github.com/SenteLabsAI/OpenExecutive/commit/24e577be7498011e735fe4b16f2a3c8c3ee462ff))
* **chat:** attach, split and save any file by one handle ([#663](https://github.com/SenteLabsAI/OpenExecutive/issues/663)) ([6cd7d4c](https://github.com/SenteLabsAI/OpenExecutive/commit/6cd7d4cb29f0dbbba7c0d4c2a8a2d5ab0dc2195f))
* **chat:** search the speaker's own earlier chats before looking things up again ([#660](https://github.com/SenteLabsAI/OpenExecutive/issues/660)) ([1ff8263](https://github.com/SenteLabsAI/OpenExecutive/commit/1ff8263dfd8254263126d2d88655a216d286403c))
* **delegation:** take replaced chat drafts out of the person's Drafts ([#655](https://github.com/SenteLabsAI/OpenExecutive/issues/655)) ([622211c](https://github.com/SenteLabsAI/OpenExecutive/commit/622211c5b9618658ff1b71c7741c2439dae136b5))
* **integrations:** decide every waiting card from a chat app ([#658](https://github.com/SenteLabsAI/OpenExecutive/issues/658)) ([49c27bb](https://github.com/SenteLabsAI/OpenExecutive/commit/49c27bbe2d851405e028b19314c3f3258dcd366b))


### Fixed

* **chat:** book on the company clock and stop false holds and flags ([#659](https://github.com/SenteLabsAI/OpenExecutive/issues/659)) ([ac38ef1](https://github.com/SenteLabsAI/OpenExecutive/commit/ac38ef1ead89d7ce764ab51505e32b74d0a47a8f))
* **chat:** stop flagging the Executive's own tool notes as email instructions ([#662](https://github.com/SenteLabsAI/OpenExecutive/issues/662)) ([8261476](https://github.com/SenteLabsAI/OpenExecutive/commit/82614765a0a73b15945fe39cfcc48de397b89e8b))
* **people:** fill contact details from signatures and add the right contacts ([#657](https://github.com/SenteLabsAI/OpenExecutive/issues/657)) ([d89c1b7](https://github.com/SenteLabsAI/OpenExecutive/commit/d89c1b7f4242603974af6d2edffcbcb92bcf1556))
* **workflows:** send Gemini's reasoning back in action steps and the designer ([#664](https://github.com/SenteLabsAI/OpenExecutive/issues/664)) ([d77a9c0](https://github.com/SenteLabsAI/OpenExecutive/commit/d77a9c09901f74e009f1f0ca11c16ea0689b90f5))

## [0.6.7](https://github.com/SenteLabsAI/OpenExecutive/compare/v0.6.6...v0.6.7) (2026-10-27)


### Added

* **briefing:** open and reply to Right now's email points from Home ([#651](https://github.com/SenteLabsAI/OpenExecutive/issues/651)) ([ddc4429](https://github.com/SenteLabsAI/OpenExecutive/commit/ddc4429112ac75f1285d6d4d35ea3e140b461344))
* **briefing:** show your own inbox in Right now and message you when it changes ([#640](https://github.com/SenteLabsAI/OpenExecutive/issues/640)) ([428456a](https://github.com/SenteLabsAI/OpenExecutive/commit/428456a73924f886a2c95c6f2539e1f2f70d00b9))
* **delegation:** open reply cards as a conversation and redraft on newer mail ([#639](https://github.com/SenteLabsAI/OpenExecutive/issues/639)) ([bd293a7](https://github.com/SenteLabsAI/OpenExecutive/commit/bd293a79bceef557a8ee9d84b4a568242bea6e7d))
* **orchestrator:** answer on a pushback model after the person pushes back ([#653](https://github.com/SenteLabsAI/OpenExecutive/issues/653)) ([3eb8242](https://github.com/SenteLabsAI/OpenExecutive/commit/3eb82426323667c3350d99d7ad4eee2b298a86a9))
* **ui:** warn when the host's user isn't who is signed in, and let hosts read who that is ([#638](https://github.com/SenteLabsAI/OpenExecutive/issues/638)) ([4c5e154](https://github.com/SenteLabsAI/OpenExecutive/commit/4c5e1542f72df1fda9263ac9e8e70d2047876a91))


### Fixed

* **attunement:** raise the open-loop caps ([#642](https://github.com/SenteLabsAI/OpenExecutive/issues/642)) ([fc0ea3c](https://github.com/SenteLabsAI/OpenExecutive/commit/fc0ea3c6214d712a8f8cc088dadb7e2aa7b78501))
* **briefing:** drop answered mail from Right now and show its steps while it updates ([#652](https://github.com/SenteLabsAI/OpenExecutive/issues/652)) ([297cbe0](https://github.com/SenteLabsAI/OpenExecutive/commit/297cbe0966cb21cabdf09ac05705dcfc948ebfea))
* **evals:** give MCP scenarios a gateway so they can reach their tools ([#563](https://github.com/SenteLabsAI/OpenExecutive/issues/563)) ([d9c629e](https://github.com/SenteLabsAI/OpenExecutive/commit/d9c629e6ba24fd7269f4ad0849f1f44b11ab0690))
* **people:** read a contact's signature from their newest signed mail, again on new mail ([#649](https://github.com/SenteLabsAI/OpenExecutive/issues/649)) ([d27ff6e](https://github.com/SenteLabsAI/OpenExecutive/commit/d27ff6ebc9132b3c986ee4b8aecb284f909f79e9))
* **people:** time the contact keeper's next run from its last run, not a restart ([#650](https://github.com/SenteLabsAI/OpenExecutive/issues/650)) ([787d070](https://github.com/SenteLabsAI/OpenExecutive/commit/787d070a6e507f41b117fc9ffef07d5a7c32e3ec))

## [0.6.6](https://github.com/SenteLabsAI/OpenExecutive/compare/v0.6.5...v0.6.6) (2026-10-26)


### Added

* **ui:** a nonce Content-Security-Policy on every page ([#623](https://github.com/SenteLabsAI/OpenExecutive/issues/623)) ([85b5945](https://github.com/SenteLabsAI/OpenExecutive/commit/85b5945c3c9130433f517931919c1b71a3d6337f))
* **ui:** confirm changes inside a frame once the browser reports the question seen ([#635](https://github.com/SenteLabsAI/OpenExecutive/issues/635)) ([9d9ca16](https://github.com/SenteLabsAI/OpenExecutive/commit/9d9ca16d0a958cfe7e7193643e999465218be901))
* **ui:** let host origins frame the UI and call a short host list ([#628](https://github.com/SenteLabsAI/OpenExecutive/issues/628)) ([42b626d](https://github.com/SenteLabsAI/OpenExecutive/commit/42b626d12199d80d116a9d20241b0874c8e004ef))
* **ui:** sum up Home under At a glance with more tiles ([#633](https://github.com/SenteLabsAI/OpenExecutive/issues/633)) ([6d20d9c](https://github.com/SenteLabsAI/OpenExecutive/commit/6d20d9c73383c0d534401496da70d62e39f793c8))


### Fixed

* **briefing:** stop first-week nudges for steps already done ([#632](https://github.com/SenteLabsAI/OpenExecutive/issues/632)) ([c04bd42](https://github.com/SenteLabsAI/OpenExecutive/commit/c04bd4235b1d91cc15ae56ae293e974226676fdd))
* **chat:** stop the host chat list growing once the mark is stored ([#634](https://github.com/SenteLabsAI/OpenExecutive/issues/634)) ([efe9dd4](https://github.com/SenteLabsAI/OpenExecutive/commit/efe9dd43bda6649e11af426a5afe189770f94556))
* **integrations:** save briefs and digests into the chat-app conversation ([#636](https://github.com/SenteLabsAI/OpenExecutive/issues/636)) ([e500883](https://github.com/SenteLabsAI/OpenExecutive/commit/e500883008cae4e4bad209c849a648fb46fae6ee))
* **ui:** count done optional rows and make adding the team optional ([#631](https://github.com/SenteLabsAI/OpenExecutive/issues/631)) ([f211b96](https://github.com/SenteLabsAI/OpenExecutive/commit/f211b96961986d6ddef3e1be201ffe54bda3613a))
* **workflows:** let chat fix a saved workflow on a card and say whose calendar a step reads ([#629](https://github.com/SenteLabsAI/OpenExecutive/issues/629)) ([582449d](https://github.com/SenteLabsAI/OpenExecutive/commit/582449d787abb11ff73773762935aff3ad80e5c9))

## [0.6.5](https://github.com/SenteLabsAI/OpenExecutive/compare/v0.6.4...v0.6.5) (2026-10-24)


### Added

* **delegation:** let the own-mail hold follow the safety level ([#614](https://github.com/SenteLabsAI/OpenExecutive/issues/614)) ([297218b](https://github.com/SenteLabsAI/OpenExecutive/commit/297218b0c8de94f55630eb205e3526144dd9b1e8))
* **orchestrator:** set the safety level per channel and check all outside content ([#612](https://github.com/SenteLabsAI/OpenExecutive/issues/612)) ([f0ae974](https://github.com/SenteLabsAI/OpenExecutive/commit/f0ae974172785c29ea251293b99378037f348dad))
* **ui:** explain the safety levels with one worked example ([#618](https://github.com/SenteLabsAI/OpenExecutive/issues/618)) ([fa5fb15](https://github.com/SenteLabsAI/OpenExecutive/commit/fa5fb1525e2a6505b78bd2ffd3ba6ab5a1b16886))


### Fixed

* **chat:** stop false mail flags and the reply's note about them ([#617](https://github.com/SenteLabsAI/OpenExecutive/issues/617)) ([7475f18](https://github.com/SenteLabsAI/OpenExecutive/commit/7475f18794ae660676b8c58e382064a5575ddab8))
* **delegation:** prove the sender on Outlook searches too ([#620](https://github.com/SenteLabsAI/OpenExecutive/issues/620)) ([c0077f6](https://github.com/SenteLabsAI/OpenExecutive/commit/c0077f6fc3e441a11609b6dbb6038f75068b0fe5))
* **delegation:** skip the content check on the Executive's own sent mail ([#619](https://github.com/SenteLabsAI/OpenExecutive/issues/619)) ([6299964](https://github.com/SenteLabsAI/OpenExecutive/commit/62999648f756d20eeccd9059961bbed66b5d73b4))
* **onboarding:** suggest a website's team as people and show setup's progress ([#610](https://github.com/SenteLabsAI/OpenExecutive/issues/610)) ([5ae4da4](https://github.com/SenteLabsAI/OpenExecutive/commit/5ae4da4e6f32c99dc61bdeea07e697ada3187f4a))
* **workflows:** send scheduled runs as a short message and never a cut-off brief ([#616](https://github.com/SenteLabsAI/OpenExecutive/issues/616)) ([a1964c8](https://github.com/SenteLabsAI/OpenExecutive/commit/a1964c8b373d70ce8d5c6bf54280e11d56ca5c31))

## [0.6.4](https://github.com/SenteLabsAI/OpenExecutive/compare/v0.6.3...v0.6.4) (2026-10-21)


### Added

* **briefing:** show the replies you're waiting on in Right now ([#606](https://github.com/SenteLabsAI/OpenExecutive/issues/606)) ([823b230](https://github.com/SenteLabsAI/OpenExecutive/commit/823b230600ecefe65c075689673d6a869abaf630))
* **delegation:** let a workflow answer an email as Handle it for me would, behind an injection check ([#605](https://github.com/SenteLabsAI/OpenExecutive/issues/605)) ([653d80e](https://github.com/SenteLabsAI/OpenExecutive/commit/653d80e2d85e2c1cc7c8ce0ce4e90e34f68f3609))
* **delegation:** send a chat draft written as you on your tap ([#604](https://github.com/SenteLabsAI/OpenExecutive/issues/604)) ([211a484](https://github.com/SenteLabsAI/OpenExecutive/commit/211a484deb2e62f9edfa9bebd8976b0ffeec3331))
* **departments:** let goals stand on their own with an owner ([#594](https://github.com/SenteLabsAI/OpenExecutive/issues/594)) ([3efcb09](https://github.com/SenteLabsAI/OpenExecutive/commit/3efcb0938b615a0a5c813c8adc69f4e858894f2b))
* **onboarding:** choose Personal or Team automatically and save goals with owners ([#595](https://github.com/SenteLabsAI/OpenExecutive/issues/595)) ([b1f6a1c](https://github.com/SenteLabsAI/OpenExecutive/commit/b1f6a1c3bbb18d5e343ff67ed1cd3d8a86c8ee70))
* **onboarding:** draft setup from the company's website ([#597](https://github.com/SenteLabsAI/OpenExecutive/issues/597)) ([af9f387](https://github.com/SenteLabsAI/OpenExecutive/commit/af9f387d96b9316b45a2a0b0f01902773353381e))
* **workflows:** let a workflow email as its creator, as a draft or sent ([#600](https://github.com/SenteLabsAI/OpenExecutive/issues/600)) ([21e14e4](https://github.com/SenteLabsAI/OpenExecutive/commit/21e14e407eece6562763a2d3505e7e1f704faabe))
* **workflows:** let a workflow read its creator's mail and calendar ([#601](https://github.com/SenteLabsAI/OpenExecutive/issues/601)) ([cf86c89](https://github.com/SenteLabsAI/OpenExecutive/commit/cf86c89a6767d05244809ecd8369857f29f41921))
* **workflows:** let a workflow that reads mail send to recipients its creator chose ([#602](https://github.com/SenteLabsAI/OpenExecutive/issues/602)) ([384a024](https://github.com/SenteLabsAI/OpenExecutive/commit/384a024a16c3ee531c72adc2a4f254e5d638a635))
* **workflows:** let action steps use the Executive's chat tools ([#599](https://github.com/SenteLabsAI/OpenExecutive/issues/599)) ([18449b7](https://github.com/SenteLabsAI/OpenExecutive/commit/18449b7b9f2d0b5c82c8a3b1b0ee639e1413864e))


### Fixed

* **briefing:** skip a sent-mail thread that fails to open in waiting-on ([#607](https://github.com/SenteLabsAI/OpenExecutive/issues/607)) ([5012783](https://github.com/SenteLabsAI/OpenExecutive/commit/50127833a0d5726317c5ad5618e1bc9f2a9d308f))
* **briefing:** stop serving a Right now that a meeting has overtaken ([#603](https://github.com/SenteLabsAI/OpenExecutive/issues/603)) ([f174588](https://github.com/SenteLabsAI/OpenExecutive/commit/f1745889230c0c459dcb3b67a872e905362ebb16))

## [0.6.3](https://github.com/SenteLabsAI/OpenExecutive/compare/v0.6.2...v0.6.3) (2026-10-21)


### Added

* **delegation:** attach up to 15 Drive files to a draft ([#581](https://github.com/SenteLabsAI/OpenExecutive/issues/581)) ([3558823](https://github.com/SenteLabsAI/OpenExecutive/commit/3558823bd21dd0259e0b35bcd5d2dca343e63266))
* **memory:** file each Learning miss under a finer cause ([#590](https://github.com/SenteLabsAI/OpenExecutive/issues/590)) ([bcdc874](https://github.com/SenteLabsAI/OpenExecutive/commit/bcdc874aba6d6da6d9784d7ba783bfe20cc3c4ae))
* **observability:** add opt-in Logfire request tracing ([#584](https://github.com/SenteLabsAI/OpenExecutive/issues/584)) ([3acb995](https://github.com/SenteLabsAI/OpenExecutive/commit/3acb995716d89f4792c8acc2ac66914505ab8a5b))
* **orchestrator:** add activity, private-row and caller options to extension tools ([#576](https://github.com/SenteLabsAI/OpenExecutive/issues/576)) ([7677540](https://github.com/SenteLabsAI/OpenExecutive/commit/767754007f0de5d4266cc591a0aa8dbdb27edbaf))
* **ui:** split Learning by category and forget several at once ([#588](https://github.com/SenteLabsAI/OpenExecutive/issues/588)) ([d4c84bc](https://github.com/SenteLabsAI/OpenExecutive/commit/d4c84bc6896cd11408162e4923af41e4a7862d51))


### Fixed

* **briefing:** read the owner's own calendar in the briefs too ([#591](https://github.com/SenteLabsAI/OpenExecutive/issues/591)) ([57c059a](https://github.com/SenteLabsAI/OpenExecutive/commit/57c059a5f4c26150bac1438e109690ed12665ca6))
* **briefing:** stop calling sent drafts unsent and stop echoing the reader's chats ([#585](https://github.com/SenteLabsAI/OpenExecutive/issues/585)) ([36f45dd](https://github.com/SenteLabsAI/OpenExecutive/commit/36f45ddb73afa6b55142cf922ce0f2e2bc4dc3be))
* **briefing:** write Right now from what moved today, with cited points ([#589](https://github.com/SenteLabsAI/OpenExecutive/issues/589)) ([ce9b06b](https://github.com/SenteLabsAI/OpenExecutive/commit/ce9b06b94125a662d71c73318d3b405b4ecb7901))
* **chat:** tell the model the current date and time on every chat turn ([#580](https://github.com/SenteLabsAI/OpenExecutive/issues/580)) ([1196957](https://github.com/SenteLabsAI/OpenExecutive/commit/1196957372f22bb02fea94276c3b52e17c3df913))
* **email:** prove senders on domains without DMARC and on Outlook mailboxes ([#583](https://github.com/SenteLabsAI/OpenExecutive/issues/583)) ([26a39ff](https://github.com/SenteLabsAI/OpenExecutive/commit/26a39ffd7650c203a6d3951a14bdc2badd88a612))

## [0.6.2](https://github.com/SenteLabsAI/OpenExecutive/compare/v0.6.1...v0.6.2) (2026-10-20)


### Added

* **briefing:** show the live brief as a Right now card on Home ([#566](https://github.com/SenteLabsAI/OpenExecutive/issues/566)) ([9121b20](https://github.com/SenteLabsAI/OpenExecutive/commit/9121b2033bf83750fe80f8107cdd28a4797a51e0))
* **chat:** approve held steps with a tap instead of saying go ([#573](https://github.com/SenteLabsAI/OpenExecutive/issues/573)) ([0bb0d5a](https://github.com/SenteLabsAI/OpenExecutive/commit/0bb0d5a933d19fddc2da8b49bff311214e975810))
* **chat:** let the Executive change things in the app from chat ([#541](https://github.com/SenteLabsAI/OpenExecutive/issues/541)) ([f36818b](https://github.com/SenteLabsAI/OpenExecutive/commit/f36818b085bf0256997ef2c18c57b4752247a831))
* **chat:** let the owner choose when outside content holds a turn ([#571](https://github.com/SenteLabsAI/OpenExecutive/issues/571)) ([96c6510](https://github.com/SenteLabsAI/OpenExecutive/commit/96c65108817a2fdd760277f5eb687e72eb482e6b))
* **delegation:** add Suggested actions On and a clearer training layout ([#560](https://github.com/SenteLabsAI/OpenExecutive/issues/560)) ([0c96fd4](https://github.com/SenteLabsAI/OpenExecutive/commit/0c96fd48b8e4f16d9e804ef040ff262f3b228390))
* **delegation:** answer meeting invites from a card, and on its own under Handle it for me ([#568](https://github.com/SenteLabsAI/OpenExecutive/issues/568)) ([85f457e](https://github.com/SenteLabsAI/OpenExecutive/commit/85f457ed97eb95bfbe72b8d2e180c7e163c36b85))
* **delegation:** attach Drive files to drafts and let a go run held steps first ([#555](https://github.com/SenteLabsAI/OpenExecutive/issues/555)) ([c887632](https://github.com/SenteLabsAI/OpenExecutive/commit/c8876325952528c12d06acdd973bf2eb91d0e8e4))
* **delegation:** let the Executive rename and move the company's own Drive files, with a tap card for the rest ([#569](https://github.com/SenteLabsAI/OpenExecutive/issues/569)) ([7124221](https://github.com/SenteLabsAI/OpenExecutive/commit/712422163865da4e25eab967fe149a0aeae707c3))
* **delegation:** let the person choose sender only or everyone on a reply card ([#556](https://github.com/SenteLabsAI/OpenExecutive/issues/556)) ([43561cf](https://github.com/SenteLabsAI/OpenExecutive/commit/43561cf666139d03c3d395ffd1d1d1198cf3e973))
* **delegation:** show reply cards closed with a one-line summary, open on tap ([#570](https://github.com/SenteLabsAI/OpenExecutive/issues/570)) ([59ef8e0](https://github.com/SenteLabsAI/OpenExecutive/commit/59ef8e04285e98254504022429978c6f22276afb))
* **delegation:** show What it does for you beside each Delegate tab ([#561](https://github.com/SenteLabsAI/OpenExecutive/issues/561)) ([4648051](https://github.com/SenteLabsAI/OpenExecutive/commit/46480512864100c08e7ad8b7844bc164b42dff6f))
* **integrations:** approve cards with buttons in Telegram ([#542](https://github.com/SenteLabsAI/OpenExecutive/issues/542)) ([62bde0b](https://github.com/SenteLabsAI/OpenExecutive/commit/62bde0b969741d74b38a6da9671a1ad16eeb241e))
* **integrations:** read Excel files in chat and images attached to emails ([#537](https://github.com/SenteLabsAI/OpenExecutive/issues/537)) ([322659d](https://github.com/SenteLabsAI/OpenExecutive/commit/322659d681c53bc3a8b9f11c247ab167041e50eb))
* **integrations:** transcribe voice notes and add a mic to web chat ([#539](https://github.com/SenteLabsAI/OpenExecutive/issues/539)) ([b3233e0](https://github.com/SenteLabsAI/OpenExecutive/commit/b3233e0fa9f35bfb70c0c3df44d90882a94cf375))
* **mcp_server:** let an AI app's turn take actions when the request allows it ([#533](https://github.com/SenteLabsAI/OpenExecutive/issues/533)) ([30319d9](https://github.com/SenteLabsAI/OpenExecutive/commit/30319d96c2434f5690f46e00e88f40c6a374d863))
* **people:** keep contacts up to date from sent mail and meetings ([#557](https://github.com/SenteLabsAI/OpenExecutive/issues/557)) ([1aa8966](https://github.com/SenteLabsAI/OpenExecutive/commit/1aa896669ef7c95ef26f2181e9377fa8f0850d77))
* **people:** reach people in the chat app they last talked in ([#544](https://github.com/SenteLabsAI/OpenExecutive/issues/544)) ([45ad765](https://github.com/SenteLabsAI/OpenExecutive/commit/45ad76578442db79bd65a0b94e7204db959e3d6b))
* **people:** remember what you deal with each person about and keep their contact details ([#579](https://github.com/SenteLabsAI/OpenExecutive/issues/579)) ([f719738](https://github.com/SenteLabsAI/OpenExecutive/commit/f719738932daa9cf6ae66e5727e0891a4b97eb05))
* pick chat apps by name, describe watches, tap answers on replies ([#543](https://github.com/SenteLabsAI/OpenExecutive/issues/543)) ([0baf9a1](https://github.com/SenteLabsAI/OpenExecutive/commit/0baf9a19cdedc6489780aa74d6f65bf14bbd73de))
* **ui:** add How it learns card and rename the screen to Learning ([#550](https://github.com/SenteLabsAI/OpenExecutive/issues/550)) ([d1c50e5](https://github.com/SenteLabsAI/OpenExecutive/commit/d1c50e58cca657770eec6038a2bf2368e90cae34))
* **ui:** keep the Topic view short with one-line topics and five per band ([#538](https://github.com/SenteLabsAI/OpenExecutive/issues/538)) ([511e1a9](https://github.com/SenteLabsAI/OpenExecutive/commit/511e1a9996243445c310df2d9ab65b8069333305))
* **ui:** show each chat's app logo instead of a channel pill ([#536](https://github.com/SenteLabsAI/OpenExecutive/issues/536)) ([3a9e2e9](https://github.com/SenteLabsAI/OpenExecutive/commit/3a9e2e99fbdb589bb6e99647da7074eb8fcd5b04))


### Fixed

* **briefing:** call people in the live header by name, not their address ([#572](https://github.com/SenteLabsAI/OpenExecutive/issues/572)) ([3f697e2](https://github.com/SenteLabsAI/OpenExecutive/commit/3f697e2db5ac3e8354d1d54c9b99000ca3cbfbdc))
* **briefing:** make briefs report the reader's day, not their own messages ([#545](https://github.com/SenteLabsAI/OpenExecutive/issues/545)) ([4b450ba](https://github.com/SenteLabsAI/OpenExecutive/commit/4b450ba512b6ecb2c6551c618dfa66f4dcee44af))
* **briefing:** name waiting drafts and say what approved app cards did ([#558](https://github.com/SenteLabsAI/OpenExecutive/issues/558)) ([80bfc74](https://github.com/SenteLabsAI/OpenExecutive/commit/80bfc740ca41c5040a10d703f579abb23b006328))
* **briefing:** treat the reader's own messages as background, not news ([#548](https://github.com/SenteLabsAI/OpenExecutive/issues/548)) ([029a7ab](https://github.com/SenteLabsAI/OpenExecutive/commit/029a7abbfc5c72acd980fad83e8e867b85171571))
* **chat:** start each tool round's text on a new paragraph ([#562](https://github.com/SenteLabsAI/OpenExecutive/issues/562)) ([dda3fc5](https://github.com/SenteLabsAI/OpenExecutive/commit/dda3fc59353932d21e2af49d1c6ccaba63af4a7f))
* **delegation:** draft a reply when a contact proposes a time ([#559](https://github.com/SenteLabsAI/OpenExecutive/issues/559)) ([0413f78](https://github.com/SenteLabsAI/OpenExecutive/commit/0413f78fc94718721fc216eabe75905891c66865))
* **delegation:** draft a reply when an answer to a call request leaves the time open ([#554](https://github.com/SenteLabsAI/OpenExecutive/issues/554)) ([479baf6](https://github.com/SenteLabsAI/OpenExecutive/commit/479baf6a9b45202f311b67fcfa832c59138e805d))
* **delegation:** read the person's own last email before sorting a reply ([#553](https://github.com/SenteLabsAI/OpenExecutive/issues/553)) ([9b594bb](https://github.com/SenteLabsAI/OpenExecutive/commit/9b594bb2bbd2e6d5103da0bad8c564137e5ecf7f))
* **delegation:** stop drafts writing the sender's name twice above the signature ([#535](https://github.com/SenteLabsAI/OpenExecutive/issues/535)) ([c049abb](https://github.com/SenteLabsAI/OpenExecutive/commit/c049abba420aceaf6d859b17ad4e57ae3fc28a99))
* **delegation:** work a typed answer into the reply draft instead of pasting it ([#567](https://github.com/SenteLabsAI/OpenExecutive/issues/567)) ([a182d80](https://github.com/SenteLabsAI/OpenExecutive/commit/a182d8083b775414767c52e46750cc7936e254cb))
* **integrations:** reply to a voice note with just the answer ([#547](https://github.com/SenteLabsAI/OpenExecutive/issues/547)) ([c14ff9e](https://github.com/SenteLabsAI/OpenExecutive/commit/c14ff9e434557651ea7a7423a4bf1db9f674f471))
* **memory:** let a name reach a lesson and keep the grader's proof to the person's words ([#551](https://github.com/SenteLabsAI/OpenExecutive/issues/551)) ([528e546](https://github.com/SenteLabsAI/OpenExecutive/commit/528e546db92342ba3aba3eb0b16191e8c6002e28))
* **memory:** review chats that read mail and count misses the product recorded ([#549](https://github.com/SenteLabsAI/OpenExecutive/issues/549)) ([fbcf3d2](https://github.com/SenteLabsAI/OpenExecutive/commit/fbcf3d2d4ad70e08ecc119f19de129b431572ef8))
* **scheduler:** stand down a follow-up already handled in chat ([#540](https://github.com/SenteLabsAI/OpenExecutive/issues/540)) ([4ac9af2](https://github.com/SenteLabsAI/OpenExecutive/commit/4ac9af2c86b622d7b8300502ac480cbf193c4a35))
* **ui:** show last period's count instead of a signed change on Done for you ([#552](https://github.com/SenteLabsAI/OpenExecutive/issues/552)) ([15964d9](https://github.com/SenteLabsAI/OpenExecutive/commit/15964d9f870332a02a12b56c7435c102633cb63c))


### Changed

* **orchestrator:** shrink the cached chat prefix ([#546](https://github.com/SenteLabsAI/OpenExecutive/issues/546)) ([50a8f1b](https://github.com/SenteLabsAI/OpenExecutive/commit/50a8f1be5f40e96a190aea2ee0b6c746fd29de1c))

## [0.6.1](https://github.com/SenteLabsAI/OpenExecutive/compare/v0.6.0...v0.6.1) (2026-10-18)


### Added

* **briefing:** show a first-week card on Home instead of the getting-started brief ([#523](https://github.com/SenteLabsAI/OpenExecutive/issues/523)) ([fd53d82](https://github.com/SenteLabsAI/OpenExecutive/commit/fd53d827ee62dbdb0cc3c7c44ec1e45c5fdfe619))
* **chat:** group chats by topic on the Chats page ([#521](https://github.com/SenteLabsAI/OpenExecutive/issues/521)) ([3c6497e](https://github.com/SenteLabsAI/OpenExecutive/commit/3c6497e6a5a4a486dbb725042d7d66b005bf4d27))
* **chat:** keep a long topic list short with areas and quiet bands ([#531](https://github.com/SenteLabsAI/OpenExecutive/issues/531)) ([88bbb78](https://github.com/SenteLabsAI/OpenExecutive/commit/88bbb78b898fc5adc24d32fd19ec5c40e9616301))
* **onboarding:** let setup answers be changed and redrafted ([#527](https://github.com/SenteLabsAI/OpenExecutive/issues/527)) ([cecb9f8](https://github.com/SenteLabsAI/OpenExecutive/commit/cecb9f8c97529e9e5b2ed36d869365c44555d56a))
* **ui:** group the Settings pages under headings ([#530](https://github.com/SenteLabsAI/OpenExecutive/issues/530)) ([86f73e5](https://github.com/SenteLabsAI/OpenExecutive/commit/86f73e56758973100bbea7746d1b862a7575d2e3))
* **ui:** say what each finished run did in Pulse's Done for you ([#528](https://github.com/SenteLabsAI/OpenExecutive/issues/528)) ([4a4494b](https://github.com/SenteLabsAI/OpenExecutive/commit/4a4494bd221aa9726adf47a106f07e93fd41b8eb))


### Fixed

* **alerts:** answer a create_alert call missing its subject or body ([#518](https://github.com/SenteLabsAI/OpenExecutive/issues/518)) ([3b6975c](https://github.com/SenteLabsAI/OpenExecutive/commit/3b6975c708bcacd30238534865744411be07f899))
* **chat:** open and delete Google Chat chats from the web ([#526](https://github.com/SenteLabsAI/OpenExecutive/issues/526)) ([b3600f1](https://github.com/SenteLabsAI/OpenExecutive/commit/b3600f1975654cbbe0b2c7f01818836768a1e733))
* **chat:** show the Executive's name over its replies ([#524](https://github.com/SenteLabsAI/OpenExecutive/issues/524)) ([5b9b79d](https://github.com/SenteLabsAI/OpenExecutive/commit/5b9b79deca654acd7f3934dbb6a827d9df85f6ed))
* **chat:** word next-message holds as a yes with a reason ([#532](https://github.com/SenteLabsAI/OpenExecutive/issues/532)) ([b62af21](https://github.com/SenteLabsAI/OpenExecutive/commit/b62af213f097b8c3ce1937528eb58d9a72bede1b))
* **memory:** keep an adapter's speaker check on turns the chat review grades ([#520](https://github.com/SenteLabsAI/OpenExecutive/issues/520)) ([cb49225](https://github.com/SenteLabsAI/OpenExecutive/commit/cb4922557e2dc121bbe08e24e87141dd7e3a54fd))
* **ui:** make the getting-started Ask button open a chat, and drop "overnight" ([#522](https://github.com/SenteLabsAI/OpenExecutive/issues/522)) ([95f98ef](https://github.com/SenteLabsAI/OpenExecutive/commit/95f98efbdaf16826eab4b0bb4f68f624e38caf64))
* **ui:** show the Home ⋯ menu only in a chat ([#525](https://github.com/SenteLabsAI/OpenExecutive/issues/525)) ([c29a90a](https://github.com/SenteLabsAI/OpenExecutive/commit/c29a90a39904518579974c13bf39d9b3623b8516))

## [0.6.0](https://github.com/SenteLabsAI/OpenExecutive/compare/v0.5.6...v0.6.0) (2026-10-16)


### Added

* **chat:** check a reply's claims against the tools it ran ([#487](https://github.com/SenteLabsAI/OpenExecutive/issues/487)) ([dcde468](https://github.com/SenteLabsAI/OpenExecutive/commit/dcde468d0e2e918e17135aab1cb9cdb71b9751d7))
* **chat:** let people in a shared chat write in it live ([#495](https://github.com/SenteLabsAI/OpenExecutive/issues/495)) ([fa4d503](https://github.com/SenteLabsAI/OpenExecutive/commit/fa4d5036eb6ae059ae4a441ff465805283bf39e7))
* **chat:** review quiet chats and fix what the replies left undone ([#490](https://github.com/SenteLabsAI/OpenExecutive/issues/490)) ([cd19d1b](https://github.com/SenteLabsAI/OpenExecutive/commit/cd19d1b7d31cd00a6042ea9a4eecd85da6c57acf))
* **chat:** show a meeting's approval card under the chat reply ([#512](https://github.com/SenteLabsAI/OpenExecutive/issues/512)) ([5f9ad3c](https://github.com/SenteLabsAI/OpenExecutive/commit/5f9ad3cd66e92a4268952c33904f06e9a1ac04f0))
* **delegation:** save a file from the owner's own mail to Drive or OneDrive ([#499](https://github.com/SenteLabsAI/OpenExecutive/issues/499)) ([b0489b2](https://github.com/SenteLabsAI/OpenExecutive/commit/b0489b2c6a45ca7ccf03801865ed09f9262631cf))
* **delegation:** show whether the mailbox sign-in includes the calendar ([#492](https://github.com/SenteLabsAI/OpenExecutive/issues/492)) ([b0ffa85](https://github.com/SenteLabsAI/OpenExecutive/commit/b0ffa85f4666eb3ff03ade996e50b43486db5236))
* **mcp:** answer MCP clients as the signed-in caller ([#498](https://github.com/SenteLabsAI/OpenExecutive/issues/498)) ([07ffd1e](https://github.com/SenteLabsAI/OpenExecutive/commit/07ffd1edd4679e2466aeaa2ea775181411804d59))
* **memory:** grade each turn in the conversation review and show what it got wrong ([#504](https://github.com/SenteLabsAI/OpenExecutive/issues/504)) ([8669a84](https://github.com/SenteLabsAI/OpenExecutive/commit/8669a8457c44c60177958000310cf599e081f131))
* **memory:** keep a lesson from a miss and read it on later turns ([#505](https://github.com/SenteLabsAI/OpenExecutive/issues/505)) ([da44f43](https://github.com/SenteLabsAI/OpenExecutive/commit/da44f43fb7957bb8169c5d65e3fb2d5213b8323f))
* **memory:** replay the misses nightly and show how many would go right today ([#506](https://github.com/SenteLabsAI/OpenExecutive/issues/506)) ([4c79fa4](https://github.com/SenteLabsAI/OpenExecutive/commit/4c79fa4d4147d0cb463c7cbd3d4e009b50ca949d))
* **orchestrator:** consult specialists for judgment questions ([#484](https://github.com/SenteLabsAI/OpenExecutive/issues/484)) ([ad56027](https://github.com/SenteLabsAI/OpenExecutive/commit/ad56027fe18c25c12c9c9e6416d10fefc68e419c))
* **ui:** give Handle it for me its own picker and split it from Act as me ([#493](https://github.com/SenteLabsAI/OpenExecutive/issues/493)) ([18356a1](https://github.com/SenteLabsAI/OpenExecutive/commit/18356a13cd2bebc4dd95c914a4d5157f6f8f65b6))
* **ui:** keep the How far it goes as you dial on Act as me only ([#482](https://github.com/SenteLabsAI/OpenExecutive/issues/482)) ([bb8e4c5](https://github.com/SenteLabsAI/OpenExecutive/commit/bb8e4c53aab56db5f19bf325857e94b9840ab1cc))
* **ui:** let the help panel answer questions about any part of the app ([#494](https://github.com/SenteLabsAI/OpenExecutive/issues/494)) ([5f734e3](https://github.com/SenteLabsAI/OpenExecutive/commit/5f734e3210a4f6d771d72f52ed1b2bff2898b971))
* **ui:** show each Delegate option as steps and rename For my inbox too ([#514](https://github.com/SenteLabsAI/OpenExecutive/issues/514)) ([15734cc](https://github.com/SenteLabsAI/OpenExecutive/commit/15734cc2758582d5ddc3b3f706596264a3f31450))
* **ui:** show plain contact lines on a person's page and name them in the breadcrumb ([#481](https://github.com/SenteLabsAI/OpenExecutive/issues/481)) ([8c8da3a](https://github.com/SenteLabsAI/OpenExecutive/commit/8c8da3a937cf6c1f3cf94865c4da13b4011a5482))
* **ui:** show who writes and who sends on What it may do ([#496](https://github.com/SenteLabsAI/OpenExecutive/issues/496)) ([3f1d22f](https://github.com/SenteLabsAI/OpenExecutive/commit/3f1d22f1d9e07263e760b6eccbc01529e9fbf1bf))


### Fixed

* **alerts:** label alerts team members raise and limit what they can dismiss ([47084a3](https://github.com/SenteLabsAI/OpenExecutive/commit/47084a3dc10eb25a06969928dec1d8d8c336f613))
* **briefing:** date inbound mail, name the reader and stop repeats in the brief ([#485](https://github.com/SenteLabsAI/OpenExecutive/issues/485)) ([871d0a6](https://github.com/SenteLabsAI/OpenExecutive/commit/871d0a6e64e84b579e1a1239494784b9f2b3af12))
* **briefing:** label the principal's own chat messages in the brief ([#515](https://github.com/SenteLabsAI/OpenExecutive/issues/515)) ([1888e3c](https://github.com/SenteLabsAI/OpenExecutive/commit/1888e3c48a143db763d35f25cbfa03b54ce85c75))
* **briefing:** stop counting chat drafts sent from Gmail as waiting ([#486](https://github.com/SenteLabsAI/OpenExecutive/issues/486)) ([23a76eb](https://github.com/SenteLabsAI/OpenExecutive/commit/23a76eb38fd054df4b835efc1f8f1efb0ed6ec1a))
* **briefing:** write every brief to its reader as you, never by name ([#516](https://github.com/SenteLabsAI/OpenExecutive/issues/516)) ([e9e4309](https://github.com/SenteLabsAI/OpenExecutive/commit/e9e4309839df9d1f99b14d9f6ac7a6827b2d05d1))
* **calendar:** read a booked event's id and Meet link only from the reply's own link ([#511](https://github.com/SenteLabsAI/OpenExecutive/issues/511)) ([a65de76](https://github.com/SenteLabsAI/OpenExecutive/commit/a65de7675458c5682597047455107457d0c40481))
* **calendar:** read workspace-mcp's plain-text reply when booking or cancelling ([#510](https://github.com/SenteLabsAI/OpenExecutive/issues/510)) ([635de4a](https://github.com/SenteLabsAI/OpenExecutive/commit/635de4a8d69ad4e1dc8c8d08bbb562447f9ede96))
* **chat:** count a channel whose adapter verified the sender as a verified surface ([#513](https://github.com/SenteLabsAI/OpenExecutive/issues/513)) ([0dd25b1](https://github.com/SenteLabsAI/OpenExecutive/commit/0dd25b16b8da8726a0c19ba7602be96113558c3b))
* **chat:** find the JSON object around prose in fast-model answers ([#488](https://github.com/SenteLabsAI/OpenExecutive/issues/488)) ([df9d7a0](https://github.com/SenteLabsAI/OpenExecutive/commit/df9d7a003b040846333d2146cc7c85076d1dd997))
* **chat:** stop teammates' lines in a shared chat from steering sends ([#501](https://github.com/SenteLabsAI/OpenExecutive/issues/501)) ([229c119](https://github.com/SenteLabsAI/OpenExecutive/commit/229c11935e0b50fc0b2ebed07096e5a4a9845c93))
* **delegation:** forward a chosen message and stop the second mail-read refusal ([#491](https://github.com/SenteLabsAI/OpenExecutive/issues/491)) ([f6d61bc](https://github.com/SenteLabsAI/OpenExecutive/commit/f6d61bcac653f1408ff66fcda955e61f1aaf4f68))
* **delegation:** stop false refusals and stray folders when saving mail files ([#502](https://github.com/SenteLabsAI/OpenExecutive/issues/502)) ([6fe4c63](https://github.com/SenteLabsAI/OpenExecutive/commit/6fe4c63d423c2d128fc1b258c332c78897a1be03))
* **integrations:** hold the whole turn for mail from outside People ([#508](https://github.com/SenteLabsAI/OpenExecutive/issues/508)) ([c200368](https://github.com/SenteLabsAI/OpenExecutive/commit/c2003684d47dcd82453fb7ed5ed9640311f8bd01))
* **monitoring:** check every redirect hop and pin the fetched IP ([#507](https://github.com/SenteLabsAI/OpenExecutive/issues/507)) ([49e0872](https://github.com/SenteLabsAI/OpenExecutive/commit/49e08727195c27db46faeaae92696e87975c7099))
* **orchestrator:** hold writes and new contacts after a turn reads outside content ([#503](https://github.com/SenteLabsAI/OpenExecutive/issues/503)) ([58f9aa2](https://github.com/SenteLabsAI/OpenExecutive/commit/58f9aa2361a757163c9e097731d50d01f7249aae))
* **scheduler:** run a teammate's scheduled follow-up as that teammate ([#500](https://github.com/SenteLabsAI/OpenExecutive/issues/500)) ([1ee5fd6](https://github.com/SenteLabsAI/OpenExecutive/commit/1ee5fd6ecc7ad71d64e66ae3edf86163de7fdd8a))
* **ui:** say plainly what Take the lead On skips ([#497](https://github.com/SenteLabsAI/OpenExecutive/issues/497)) ([a77d55b](https://github.com/SenteLabsAI/OpenExecutive/commit/a77d55b3966bee5a5d4eb0fac10c1c6b667da3dc))


### Changed

* **config:** build settings once and rebuild only when their inputs change ([#489](https://github.com/SenteLabsAI/OpenExecutive/issues/489)) ([04612b1](https://github.com/SenteLabsAI/OpenExecutive/commit/04612b13edd915c55dff4ea2ed49e79ce9667268))

## [0.5.6](https://github.com/SenteLabsAI/OpenExecutive/compare/v0.5.5...v0.5.6) (2026-10-14)


### Added

* **briefing:** approve a proposal card on the server ([#458](https://github.com/SenteLabsAI/OpenExecutive/issues/458)) ([99eca81](https://github.com/SenteLabsAI/OpenExecutive/commit/99eca81dcb5fc71d6511495f5a739f1af767ea1a))
* **briefing:** open the first week's briefs with getting-started moves ([#465](https://github.com/SenteLabsAI/OpenExecutive/issues/465)) ([1a28256](https://github.com/SenteLabsAI/OpenExecutive/commit/1a28256e14c11f9e50a5b7a01d0c7510f4e844bd))
* **chat:** pin, rename, share, export and redo the last turn ([#471](https://github.com/SenteLabsAI/OpenExecutive/issues/471)) ([8068e43](https://github.com/SenteLabsAI/OpenExecutive/commit/8068e43144ca80aae699dbbb16ff9f63e0ffb29f))
* **delegation:** add What it may do and one dial for acting as you ([#473](https://github.com/SenteLabsAI/OpenExecutive/issues/473)) ([c8eec03](https://github.com/SenteLabsAI/OpenExecutive/commit/c8eec039c1cba71405a8b516c8b30d7c75fc9d33))
* **delegation:** read the person's own calendar under Act as me ([#469](https://github.com/SenteLabsAI/OpenExecutive/issues/469)) ([b94352b](https://github.com/SenteLabsAI/OpenExecutive/commit/b94352bb7c3be8f4d6659cfc325d1aa798cc3b75))
* **onboarding:** open the first hour on a question and the first week's brief ([#476](https://github.com/SenteLabsAI/OpenExecutive/issues/476)) ([6a232ec](https://github.com/SenteLabsAI/OpenExecutive/commit/6a232ec1f4eba0bcd698c8f4d158b13823a21047))
* **orchestrator:** hold a chat-channel sender's sends when they match no one on People ([#462](https://github.com/SenteLabsAI/OpenExecutive/issues/462)) ([5541ed0](https://github.com/SenteLabsAI/OpenExecutive/commit/5541ed062d2579a4764afb3681b766a1b0543478))
* **orchestrator:** put a team member's chat sends and edits under department authority ([#459](https://github.com/SenteLabsAI/OpenExecutive/issues/459)) ([8b195c2](https://github.com/SenteLabsAI/OpenExecutive/commit/8b195c2b566e92394aecfffb90ae921585b15202))
* **today:** show the owner what the Executive did and tell people their tasks ([#464](https://github.com/SenteLabsAI/OpenExecutive/issues/464)) ([de3c788](https://github.com/SenteLabsAI/OpenExecutive/commit/de3c7888792b57590feadd16d37845dee43427eb))
* **ui:** redraw the Executive's mark as the Council Ring ([#461](https://github.com/SenteLabsAI/OpenExecutive/issues/461)) ([35808c2](https://github.com/SenteLabsAI/OpenExecutive/commit/35808c2b36456892aa67ab1f797a5574f26a1f08))


### Fixed

* **chat:** re-read a resumed chat's transcript every turn ([#468](https://github.com/SenteLabsAI/OpenExecutive/issues/468)) ([f9fcb8b](https://github.com/SenteLabsAI/OpenExecutive/commit/f9fcb8bc3ffdf1d632d97310be26e482c9333189))
* **delegation:** resolve the Act as me caller through the shared caller resolver ([#478](https://github.com/SenteLabsAI/OpenExecutive/issues/478)) ([7e04496](https://github.com/SenteLabsAI/OpenExecutive/commit/7e044965182380bf4f9f83401e5e39e7eac686e4))
* **delegation:** resolve the What it may do viewer through the shared caller resolver ([#477](https://github.com/SenteLabsAI/OpenExecutive/issues/477)) ([7189ce5](https://github.com/SenteLabsAI/OpenExecutive/commit/7189ce55f0067e500a7a9fe40453b99ab37d7fbd))
* **delegation:** show all-day calendar events on their own day ([#470](https://github.com/SenteLabsAI/OpenExecutive/issues/470)) ([00290b4](https://github.com/SenteLabsAI/OpenExecutive/commit/00290b4206aa626bbf500594311d2e7001f81203))
* **integrations:** give email turns, gateway calls and the chat stream deadlines ([#463](https://github.com/SenteLabsAI/OpenExecutive/issues/463)) ([a7ef7a9](https://github.com/SenteLabsAI/OpenExecutive/commit/a7ef7a920a0fa87a94de2758f48c62dd1ea6543a))
* **integrations:** log a mail source whose loop stops with an error ([#474](https://github.com/SenteLabsAI/OpenExecutive/issues/474)) ([5bf5dba](https://github.com/SenteLabsAI/OpenExecutive/commit/5bf5dbaa32796db0ca11c2b4f47927819e1a8a5b))
* **integrations:** put an email that got no reply in Needs you ([#479](https://github.com/SenteLabsAI/OpenExecutive/issues/479)) ([4b6ede6](https://github.com/SenteLabsAI/OpenExecutive/commit/4b6ede6bd942e3b012eba67b60cd0373b02abcb6))
* **orchestrator:** find mail the reader is on even when a teammate is too ([#475](https://github.com/SenteLabsAI/OpenExecutive/issues/475)) ([25c827b](https://github.com/SenteLabsAI/OpenExecutive/commit/25c827bdcc3df9f7cf050a6b72ea89bd0747d43b))

## [0.5.5](https://github.com/SenteLabsAI/OpenExecutive/compare/v0.5.4...v0.5.5) (2026-10-13)


### Added

* **api:** answer a chat to the end on the server with POST /chat/background ([#431](https://github.com/SenteLabsAI/OpenExecutive/issues/431)) ([e8f2b19](https://github.com/SenteLabsAI/OpenExecutive/commit/e8f2b19234a41cc49deb35f3015de209bb442e48))
* **api:** report the pinned Google tools priming could not find ([#428](https://github.com/SenteLabsAI/OpenExecutive/issues/428)) ([b49c5f6](https://github.com/SenteLabsAI/OpenExecutive/commit/b49c5f64436a1f58a114b61da62ab9ba2cfe3844))
* **chat:** give each chat in the list its last line ([#440](https://github.com/SenteLabsAI/OpenExecutive/issues/440)) ([d9d2d55](https://github.com/SenteLabsAI/OpenExecutive/commit/d9d2d5570fb12bd7893cb293964078a416fe3495))
* **departments:** check in weekly by default, with a plain schedule picker ([#455](https://github.com/SenteLabsAI/OpenExecutive/issues/455)) ([861c8dc](https://github.com/SenteLabsAI/OpenExecutive/commit/861c8dcbfaa483ca20172a7765f03b41c68d10b3))
* **evals:** pick the judge model with EVAL_JUDGE_MODEL ([#446](https://github.com/SenteLabsAI/OpenExecutive/issues/446)) ([0964522](https://github.com/SenteLabsAI/OpenExecutive/commit/096452239c789b95f4880ce9250a490145600d07))
* **integrations:** say it is an AI on mail and chat the Executive sends ([#449](https://github.com/SenteLabsAI/OpenExecutive/issues/449)) ([b5677f4](https://github.com/SenteLabsAI/OpenExecutive/commit/b5677f48d97a2c799b86a8a04d2d5f013bbb4d53))
* **onboarding:** send the owner to setup, keep the interview, name their row, add a checklist ([26451db](https://github.com/SenteLabsAI/OpenExecutive/commit/26451db5f835d25466c2f8fedfd02cb4ff44e4a0))
* **people:** add quiet hours and a digest setting for the Executive's own messages ([#457](https://github.com/SenteLabsAI/OpenExecutive/issues/457)) ([0545f35](https://github.com/SenteLabsAI/OpenExecutive/commit/0545f356ffc462343b4a7b018405ab84ff9a9ec5))
* **scheduler:** retry the MCP gateway and say why a brief was not sent ([#448](https://github.com/SenteLabsAI/OpenExecutive/issues/448)) ([d11d802](https://github.com/SenteLabsAI/OpenExecutive/commit/d11d802870642fa9748e4fb2283cbb59f107904f))
* **slack:** take Slack events over HTTP at /webhook/slack ([#444](https://github.com/SenteLabsAI/OpenExecutive/issues/444)) ([9a662f2](https://github.com/SenteLabsAI/OpenExecutive/commit/9a662f2773099625c55834670223afc7a5b4949e))


### Fixed

* **alerts:** name chat senders by their People record in triage ([#434](https://github.com/SenteLabsAI/OpenExecutive/issues/434)) ([85f0350](https://github.com/SenteLabsAI/OpenExecutive/commit/85f0350609bf337b3bab3ab42f017f147038f2a1))
* **api:** drop the localhost CORS origins on a public deployment ([#452](https://github.com/SenteLabsAI/OpenExecutive/issues/452)) ([e8bac77](https://github.com/SenteLabsAI/OpenExecutive/commit/e8bac77f8878c2ca752ba4b28a20b2652fe0a266))
* **audit:** log model usage from every call site ([#427](https://github.com/SenteLabsAI/OpenExecutive/issues/427)) ([37d97b3](https://github.com/SenteLabsAI/OpenExecutive/commit/37d97b336b5734f4f07e6c7ed7fa6ed4e3cc91dc))
* **briefing:** let owners snooze cards and rerun failed scheduled runs ([#456](https://github.com/SenteLabsAI/OpenExecutive/issues/456)) ([714ade9](https://github.com/SenteLabsAI/OpenExecutive/commit/714ade96ab620300594ca45b2a54c9ac5732a7f4))
* **chat:** keep a teammate's chats and activity private to them ([#439](https://github.com/SenteLabsAI/OpenExecutive/issues/439)) ([4d39810](https://github.com/SenteLabsAI/OpenExecutive/commit/4d39810f51a254df7395f60f013a93830dc6841d))
* **chat:** keep a teammate's mail with the Executive private to them ([#433](https://github.com/SenteLabsAI/OpenExecutive/issues/433)) ([80c297b](https://github.com/SenteLabsAI/OpenExecutive/commit/80c297b3fc9705cd451bb70a913e9ddaecadf0df))
* **chat:** word the suggested follow-up as the user's own request ([#442](https://github.com/SenteLabsAI/OpenExecutive/issues/442)) ([b0bad78](https://github.com/SenteLabsAI/OpenExecutive/commit/b0bad78d709d66fc18c0a96f984bbe6f5f50c03e))
* **integrations:** drop replayed and retried Slack events ([#454](https://github.com/SenteLabsAI/OpenExecutive/issues/454)) ([ef390b7](https://github.com/SenteLabsAI/OpenExecutive/commit/ef390b75a16195165634da503ec52e3bfde8e382))
* **integrations:** keep outside text from booking or cancelling meetings ([#443](https://github.com/SenteLabsAI/OpenExecutive/issues/443)) ([290f6d3](https://github.com/SenteLabsAI/OpenExecutive/commit/290f6d376f1482eab244169abcf39a0b2a6349bb))
* **integrations:** retry a Telegram reply as plain text only on a refusal ([#437](https://github.com/SenteLabsAI/OpenExecutive/issues/437)) ([681e237](https://github.com/SenteLabsAI/OpenExecutive/commit/681e237544cd270ea253170aef3dc452864f3bc1))
* **integrations:** show Telegram replies' Markdown as formatting ([#436](https://github.com/SenteLabsAI/OpenExecutive/issues/436)) ([e510133](https://github.com/SenteLabsAI/OpenExecutive/commit/e5101338303fd0b28f3bd9fb3cc96ffe221420eb))
* **knowledge:** read scanned PDFs from Drive with OCR ([#453](https://github.com/SenteLabsAI/OpenExecutive/issues/453)) ([eb70dfe](https://github.com/SenteLabsAI/OpenExecutive/commit/eb70dfe9c2e46502a708728d54031b065978a323))
* **providers:** keep the question's shape so the second call reads its cache ([#445](https://github.com/SenteLabsAI/OpenExecutive/issues/445)) ([0f55f64](https://github.com/SenteLabsAI/OpenExecutive/commit/0f55f643954f0ffe7fc5f52791040a94ba2d42a8))


### Changed

* **chat:** cache each question's context once and cap knowledge excerpts ([#432](https://github.com/SenteLabsAI/OpenExecutive/issues/432)) ([bc6d4e8](https://github.com/SenteLabsAI/OpenExecutive/commit/bc6d4e874b4cb7d7af35d0fc5995c710fdfd0ae7))
* **chat:** read only the start of each chat's last message for its preview ([#441](https://github.com/SenteLabsAI/OpenExecutive/issues/441)) ([fa86287](https://github.com/SenteLabsAI/OpenExecutive/commit/fa8628794cc4fdcd23e03fcc6e3094453e1b6e43))

## [0.5.4](https://github.com/SenteLabsAI/OpenExecutive/compare/v0.5.3...v0.5.4) (2026-10-10)


### Added

* **chat:** cut chat-app chats into conversations and search inside chats ([#413](https://github.com/SenteLabsAI/OpenExecutive/issues/413)) ([3915b6b](https://github.com/SenteLabsAI/OpenExecutive/commit/3915b6b2ec7455e2b0c3203e01adb818c9783f92))
* **chat:** let a later-registered adapter cut its own old chat history ([#416](https://github.com/SenteLabsAI/OpenExecutive/issues/416)) ([07d6af5](https://github.com/SenteLabsAI/OpenExecutive/commit/07d6af53ab01d2cdd863a8f59f8e10bd86909009))
* **delegation:** edit a waiting reply on its card and keep replies out of Drafts by default ([#423](https://github.com/SenteLabsAI/OpenExecutive/issues/423)) ([c480289](https://github.com/SenteLabsAI/OpenExecutive/commit/c480289ace443926962840bd79f869724fbed7c0))
* **org:** start new workspaces with no departments ([#422](https://github.com/SenteLabsAI/OpenExecutive/issues/422)) ([e2574c1](https://github.com/SenteLabsAI/OpenExecutive/commit/e2574c1eb8e9fb2a5dc13f78bdcd93941370589c))
* **ui:** lay out Pulse as one overview with focused screens ([#418](https://github.com/SenteLabsAI/OpenExecutive/issues/418)) ([62f1db4](https://github.com/SenteLabsAI/OpenExecutive/commit/62f1db454da25639077e1df7b6de1230c7cba091))
* **ui:** put Act as me, Handle it for me and Take the lead under Delegate ([#417](https://github.com/SenteLabsAI/OpenExecutive/issues/417)) ([faf20f2](https://github.com/SenteLabsAI/OpenExecutive/commit/faf20f2532ca31f7e4c0b9edb5217c07f3ef3663))
* **ui:** show what Pulse remembers above the schedule lists ([#421](https://github.com/SenteLabsAI/OpenExecutive/issues/421)) ([d20526f](https://github.com/SenteLabsAI/OpenExecutive/commit/d20526f57efd993c025932cd410b15533d8ca818))
* **workflows:** fold playbooks into workflows ([#415](https://github.com/SenteLabsAI/OpenExecutive/issues/415)) ([f41a915](https://github.com/SenteLabsAI/OpenExecutive/commit/f41a9158095fe080744191868d7793b1dd1989ea))
* **workflows:** let an extension offer its tools to workflow action steps ([#419](https://github.com/SenteLabsAI/OpenExecutive/issues/419)) ([d765eef](https://github.com/SenteLabsAI/OpenExecutive/commit/d765eef0ed6c2657d7201862c8a15c30bececbd8))
* **workflows:** run a job in the local sandbox when the remote runner turns it away ([#424](https://github.com/SenteLabsAI/OpenExecutive/issues/424)) ([ff43129](https://github.com/SenteLabsAI/OpenExecutive/commit/ff43129829ece60a4e8f21060a9da320ff66430f))


### Fixed

* **prompts:** scope the Google manifest to the services and tier workspace-mcp loaded ([#425](https://github.com/SenteLabsAI/OpenExecutive/issues/425)) ([be279b5](https://github.com/SenteLabsAI/OpenExecutive/commit/be279b53077d1bc65b2b6d226e54e2f12508616c))
* **ui:** tidy the new-workflow chat and the page after saving a workflow ([#412](https://github.com/SenteLabsAI/OpenExecutive/issues/412)) ([a13d6f3](https://github.com/SenteLabsAI/OpenExecutive/commit/a13d6f38f29459e98ea1d1ba8fef300952f1f29a))

## [0.5.3](https://github.com/SenteLabsAI/OpenExecutive/compare/v0.5.2...v0.5.3) (2026-10-09)


### Added

* **agents:** refresh the default models ([#390](https://github.com/SenteLabsAI/OpenExecutive/issues/390)) ([b747bee](https://github.com/SenteLabsAI/OpenExecutive/commit/b747bee881f733792608a5a445fb34ff3fff5288))
* **chat:** name connected tools in plain words and collapse repeated chips ([#394](https://github.com/SenteLabsAI/OpenExecutive/issues/394)) ([1ce8d97](https://github.com/SenteLabsAI/OpenExecutive/commit/1ce8d972b3f2b3a5ec496750321f5e2c5a7a9505))
* **delegation:** add an In training step to Handle it for me ([#403](https://github.com/SenteLabsAI/OpenExecutive/issues/403)) ([f581e8c](https://github.com/SenteLabsAI/OpenExecutive/commit/f581e8c4cd4092c9e02948e5115bd956815a464b))
* **delegation:** add reminders and forward-as-draft to Act as me ([#387](https://github.com/SenteLabsAI/OpenExecutive/issues/387)) ([bbfc6c3](https://github.com/SenteLabsAI/OpenExecutive/commit/bbfc6c3d150ee3db51722e618d0a95925e8eded1))
* **delegation:** find and reopen the person's own emails across conversations ([#397](https://github.com/SenteLabsAI/OpenExecutive/issues/397)) ([49ed3cc](https://github.com/SenteLabsAI/OpenExecutive/commit/49ed3cccc07f2b1bc9cdc600b43fa97d3fa25cb3))
* **delegation:** leave approval cards for actions an email calls for ([#388](https://github.com/SenteLabsAI/OpenExecutive/issues/388)) ([44a1807](https://github.com/SenteLabsAI/OpenExecutive/commit/44a1807067ae8a0e3924639b6a947881fae2cbfe))
* **delegation:** lock down only the turn that read the mail ([#385](https://github.com/SenteLabsAI/OpenExecutive/issues/385)) ([a794917](https://github.com/SenteLabsAI/OpenExecutive/commit/a794917b85e94cbaa88582e955b8ba057712c918))
* **delegation:** put each Act as me setting in training on its own ([#408](https://github.com/SenteLabsAI/OpenExecutive/issues/408)) ([7ae0737](https://github.com/SenteLabsAI/OpenExecutive/commit/7ae0737f023845b29713a1f3d3db9bdf23dc77d7))
* **delegation:** read the speaker's own mailbox and attachments from chat ([#384](https://github.com/SenteLabsAI/OpenExecutive/issues/384)) ([5ae7674](https://github.com/SenteLabsAI/OpenExecutive/commit/5ae76741e0b9ffdb997130f6a10a45a1f3400b8f))
* **memory:** let each person share their work style with the team ([#391](https://github.com/SenteLabsAI/OpenExecutive/issues/391)) ([dee0275](https://github.com/SenteLabsAI/OpenExecutive/commit/dee02752d8f84448a9c3771613410a7397ce847d))
* **orchestrator:** add an In training mode to Take the lead ([#400](https://github.com/SenteLabsAI/OpenExecutive/issues/400)) ([57937ac](https://github.com/SenteLabsAI/OpenExecutive/commit/57937ac0a46beff20e8d698113458879934e60a3))
* **orchestrator:** let an installed extension add chat tools and a kind of document ([#410](https://github.com/SenteLabsAI/OpenExecutive/issues/410)) ([dc3c105](https://github.com/SenteLabsAI/OpenExecutive/commit/dc3c10539b7f63f47fc03c0ef570f0ff68f32755))
* **scripts:** let the Executive build and keep its own tools ([#383](https://github.com/SenteLabsAI/OpenExecutive/issues/383)) ([5e4348d](https://github.com/SenteLabsAI/OpenExecutive/commit/5e4348dc8731380e9302b3a2ba0083d5671eaf99))
* **workflows:** edit a saved workflow by conversation ([#380](https://github.com/SenteLabsAI/OpenExecutive/issues/380)) ([a4677ad](https://github.com/SenteLabsAI/OpenExecutive/commit/a4677addc3b8c784af8e28bd354d598f2da960d7))
* **workflows:** let Python jobs run on a separate runner ([#402](https://github.com/SenteLabsAI/OpenExecutive/issues/402)) ([d266972](https://github.com/SenteLabsAI/OpenExecutive/commit/d266972a9b4cf43ee354d74caa06a7b93fb2ba8b))
* **workflows:** run Python jobs on files and keep them as custom tools ([#386](https://github.com/SenteLabsAI/OpenExecutive/issues/386)) ([f7a759d](https://github.com/SenteLabsAI/OpenExecutive/commit/f7a759d6fa711924282dbf973fef5ccfe6eab0e3))


### Fixed

* **chat:** label a calendar delete through manage_event as a removal ([#395](https://github.com/SenteLabsAI/OpenExecutive/issues/395)) ([f060ee7](https://github.com/SenteLabsAI/OpenExecutive/commit/f060ee7bb2d003bdbaa1ad09fb18e152aed9d7f6))
* **delegation:** ask instead of block after reading mail ([#405](https://github.com/SenteLabsAI/OpenExecutive/issues/405)) ([4a2ff41](https://github.com/SenteLabsAI/OpenExecutive/commit/4a2ff419c77a1fbadf412f6eb8253351d35ecf15))
* **delegation:** let Drive, Docs and Sheets reads run after a mail read ([#396](https://github.com/SenteLabsAI/OpenExecutive/issues/396)) ([643287c](https://github.com/SenteLabsAI/OpenExecutive/commit/643287cdfb1e61c7d8bd6ea994be332a858ba593))
* **delegation:** lock only links, scripts and broadcasts after a mail read ([#401](https://github.com/SenteLabsAI/OpenExecutive/issues/401)) ([deb44bd](https://github.com/SenteLabsAI/OpenExecutive/commit/deb44bd2be252de9021a178d4c035aac12ff9a6f))
* **deps:** bake the tool-search model with the fastembed the gateway runs ([#392](https://github.com/SenteLabsAI/OpenExecutive/issues/392)) ([96d5e3a](https://github.com/SenteLabsAI/OpenExecutive/commit/96d5e3acd60e9e2c3b9b6c8d0de05a1628464b9a))
* **orchestrator:** gate send_slack_dm on the People roster ([#404](https://github.com/SenteLabsAI/OpenExecutive/issues/404)) ([14f785f](https://github.com/SenteLabsAI/OpenExecutive/commit/14f785f57d841e1f21b6ed7d5f3914f32add28f2))
* **orchestrator:** send a message only to the principal without an approval card ([#393](https://github.com/SenteLabsAI/OpenExecutive/issues/393)) ([417771c](https://github.com/SenteLabsAI/OpenExecutive/commit/417771c20641009cce7f3123dd5f88bd1c987749))
* **orchestrator:** withhold run_script from turns that are not the principal's ([#411](https://github.com/SenteLabsAI/OpenExecutive/issues/411)) ([f87f137](https://github.com/SenteLabsAI/OpenExecutive/commit/f87f1375ee5afdc05bffee8b96e4e61de2737efa))
* **workflows:** offer Python jobs without files and name a runner's extra libraries ([#409](https://github.com/SenteLabsAI/OpenExecutive/issues/409)) ([e290c37](https://github.com/SenteLabsAI/OpenExecutive/commit/e290c372fb1e359387c9b4236f5931aee6965124))


### Changed

* **orchestrator:** cache the conversation history between messages ([#389](https://github.com/SenteLabsAI/OpenExecutive/issues/389)) ([2f9560b](https://github.com/SenteLabsAI/OpenExecutive/commit/2f9560b21c28795f9323cebc9eb71662453ed5cc))
* **orchestrator:** offer less common tools on demand and trim tool results and specialist lookups ([#406](https://github.com/SenteLabsAI/OpenExecutive/issues/406)) ([303d45e](https://github.com/SenteLabsAI/OpenExecutive/commit/303d45eaa0b2323f2e9646d19bf35dbcc98c6d71))
* **orchestrator:** share one reading budget per turn and build a tool for multi-read answers ([#407](https://github.com/SenteLabsAI/OpenExecutive/issues/407)) ([1548742](https://github.com/SenteLabsAI/OpenExecutive/commit/15487421f6b498826b6c5d347f888c607da771dc))

## [0.5.2](https://github.com/SenteLabsAI/OpenExecutive/compare/v0.5.1...v0.5.2) (2026-10-06)


### Added

* **delegation:** let people describe how they write in their own words ([#362](https://github.com/SenteLabsAI/OpenExecutive/issues/362)) ([593741e](https://github.com/SenteLabsAI/OpenExecutive/commit/593741ee2b24ba3ced6294683a8e09f1fd05909a))
* **onboarding:** describe your work first, then ask what's missing ([#377](https://github.com/SenteLabsAI/OpenExecutive/issues/377)) ([8e112dc](https://github.com/SenteLabsAI/OpenExecutive/commit/8e112dcf3e82901c78d9a3677a119217768ca51e))
* **providers:** default to Claude Sonnet 5.5 and Opus 5.5 ([#371](https://github.com/SenteLabsAI/OpenExecutive/issues/371)) ([12b89ce](https://github.com/SenteLabsAI/OpenExecutive/commit/12b89cec4aef884b88cebe9e8522c0731608224e))
* **ui:** move your own memory card to Settings as About you ([#359](https://github.com/SenteLabsAI/OpenExecutive/issues/359)) ([dad7384](https://github.com/SenteLabsAI/OpenExecutive/commit/dad7384202a14657f287b8c1dff8e16ba29f9582))
* **ui:** play the Council Consult animation while the Executive works ([#368](https://github.com/SenteLabsAI/OpenExecutive/issues/368)) ([639f968](https://github.com/SenteLabsAI/OpenExecutive/commit/639f968d2eaa784054202f38a1e74280996511e4))
* **ui:** reword the who-is-it-for setup choice as Personal and Team ([#375](https://github.com/SenteLabsAI/OpenExecutive/issues/375)) ([892e96b](https://github.com/SenteLabsAI/OpenExecutive/commit/892e96b07aad98a0cc448ee0d926c0ad80b03250))
* **workflows:** let the morning reflection search the knowledge base ([#364](https://github.com/SenteLabsAI/OpenExecutive/issues/364)) ([e7106ab](https://github.com/SenteLabsAI/OpenExecutive/commit/e7106ab6d298dd719c830e06247d9298db0f2176))


### Fixed

* **delegation:** let the email's own greeting decide who a group email asks ([#365](https://github.com/SenteLabsAI/OpenExecutive/issues/365)) ([8145855](https://github.com/SenteLabsAI/OpenExecutive/commit/814585594ab802e3f5c714d3a7c5af311cae832b))
* **integrations:** stop logging the start of each email body ([#367](https://github.com/SenteLabsAI/OpenExecutive/issues/367)) ([35a1e6c](https://github.com/SenteLabsAI/OpenExecutive/commit/35a1e6c6158d9f3033ca3970a4cc6b22eaaf9937))
* **onboarding:** keep going when a setup turn returns prose or a null hint ([#378](https://github.com/SenteLabsAI/OpenExecutive/issues/378)) ([fd3e7bb](https://github.com/SenteLabsAI/OpenExecutive/commit/fd3e7bb7dbd8f540cae0d112f9c22a8a1550d7b8))
* **people:** point roster emails at Home and name who a reply is about ([#366](https://github.com/SenteLabsAI/OpenExecutive/issues/366)) ([8c15b9d](https://github.com/SenteLabsAI/OpenExecutive/commit/8c15b9d8b7376671bed6997331dd626eee56415b))
* **ui:** hide the Always asks first switches while Take the lead is off ([#360](https://github.com/SenteLabsAI/OpenExecutive/issues/360)) ([f1988d6](https://github.com/SenteLabsAI/OpenExecutive/commit/f1988d657a34a9919c07afb17922ae6ad4f0dc50))
* **ui:** keep the watch list page from scrolling the whole screen on phones ([#363](https://github.com/SenteLabsAI/OpenExecutive/issues/363)) ([4cd1136](https://github.com/SenteLabsAI/OpenExecutive/commit/4cd1136e3672ac5e3f4de6fe8abc8017f7e16edb))
* **ui:** put Dismiss and Edit in Gmail beside Send on reply cards ([#358](https://github.com/SenteLabsAI/OpenExecutive/issues/358)) ([7a278fa](https://github.com/SenteLabsAI/OpenExecutive/commit/7a278fae8e022283f0eb3985b737afd0eb4e9799))

## [0.5.1](https://github.com/SenteLabsAI/OpenExecutive/compare/v0.5.0...v0.5.1) (2026-10-04)


### Added

* **delegation:** send inbox replies on their own under Handle it for me ([#353](https://github.com/SenteLabsAI/OpenExecutive/issues/353)) ([23af959](https://github.com/SenteLabsAI/OpenExecutive/commit/23af959100f7d66b87c9caa54df3370907f4b546))
* **orchestrator:** let the Executive take the lead behind one approval gate ([#355](https://github.com/SenteLabsAI/OpenExecutive/issues/355)) ([f341051](https://github.com/SenteLabsAI/OpenExecutive/commit/f3410516d10c623eb301276cebf6193d8b9a5553))


### Fixed

* **ui:** harden the UI for phones, readability and plain wording ([#357](https://github.com/SenteLabsAI/OpenExecutive/issues/357)) ([d46eee5](https://github.com/SenteLabsAI/OpenExecutive/commit/d46eee56d274823ee90f238de463d812d6244a39))

## [0.5.0](https://github.com/SenteLabsAI/OpenExecutive/compare/v0.4.6...v0.5.0) (2026-10-03)


### Added

* **chat:** fold messages sent mid-turn into the running answer ([#352](https://github.com/SenteLabsAI/OpenExecutive/issues/352)) ([bba990f](https://github.com/SenteLabsAI/OpenExecutive/commit/bba990f20dab7559967010e65b65630f1a35c684))
* **delegation:** check Act as me drafts against what the writer already told those people ([#350](https://github.com/SenteLabsAI/OpenExecutive/issues/350)) ([0543e92](https://github.com/SenteLabsAI/OpenExecutive/commit/0543e928543f456586dbed04b38b1280753dbbab))
* **memory:** bring Always in the loop notes into the owner's briefs and remind when due ([#348](https://github.com/SenteLabsAI/OpenExecutive/issues/348)) ([a5b399d](https://github.com/SenteLabsAI/OpenExecutive/commit/a5b399d1da2708e07299b80b99ad146db3731835))
* **memory:** keep notes of what people say in chat ([#346](https://github.com/SenteLabsAI/OpenExecutive/issues/346)) ([eebda07](https://github.com/SenteLabsAI/OpenExecutive/commit/eebda072821a3294c2ce09b9c3cd2f7372a44885))
* **memory:** keep private notes from replies you approve and send ([#342](https://github.com/SenteLabsAI/OpenExecutive/issues/342)) ([96098b7](https://github.com/SenteLabsAI/OpenExecutive/commit/96098b7d2a5898c5970a207582a8b982580ea329))
* **ui:** add the History tab and settings for Always in the loop ([#344](https://github.com/SenteLabsAI/OpenExecutive/issues/344)) ([870ff2b](https://github.com/SenteLabsAI/OpenExecutive/commit/870ff2b146b84faf12892eba132ae3b42b8e9e1d))
* **ui:** move the Agent Council's Advanced toggle into the agent panel ([#345](https://github.com/SenteLabsAI/OpenExecutive/issues/345)) ([29de6ca](https://github.com/SenteLabsAI/OpenExecutive/commit/29de6ca9eb869b49c42f611cc03e039e8f8f20ce))
* **ui:** simplify every screen with a six-place menu and focused pages ([3155921](https://github.com/SenteLabsAI/OpenExecutive/commit/3155921a77a77057115f3c5c40018d1997ce749a))


### Fixed

* **artifacts:** keep each document private to the person who made it ([#351](https://github.com/SenteLabsAI/OpenExecutive/issues/351)) ([cbaad6f](https://github.com/SenteLabsAI/OpenExecutive/commit/cbaad6fc8109bde49cce6b9644a51f6de9ccd2d9))
* **delegation:** stop drafting inbox replies to group emails that ask someone else ([#343](https://github.com/SenteLabsAI/OpenExecutive/issues/343)) ([5da0b29](https://github.com/SenteLabsAI/OpenExecutive/commit/5da0b29821e54bc2651d51280a14388636160ca6))


### Changed

* **ci:** run tests with temp files in RAM and parse the package once ([#339](https://github.com/SenteLabsAI/OpenExecutive/issues/339)) ([75e3163](https://github.com/SenteLabsAI/OpenExecutive/commit/75e31638496feed9f28f6258be7f8ea8089d667b))

## [0.4.6](https://github.com/SenteLabsAI/OpenExecutive/compare/v0.4.5...v0.4.6) (2026-10-02)


### Added

* **auth:** add SSO sign-in through any OpenID Connect provider ([#338](https://github.com/SenteLabsAI/OpenExecutive/issues/338)) ([d338f1f](https://github.com/SenteLabsAI/OpenExecutive/commit/d338f1f9088fefca2d6cbe4e760bd1261b33813a))
* **delegation:** let Act as me use an Outlook mailbox ([#336](https://github.com/SenteLabsAI/OpenExecutive/issues/336)) ([6b7957e](https://github.com/SenteLabsAI/OpenExecutive/commit/6b7957eef63a6e113944a0601e2681efb91013f8))
* **integrations:** add a Microsoft 365 (Outlook) mail and calendar backend ([#326](https://github.com/SenteLabsAI/OpenExecutive/issues/326)) ([5ec59a4](https://github.com/SenteLabsAI/OpenExecutive/commit/5ec59a4ccc2a8291693fbd22ec683bcf55da16cd))
* **integrations:** sync OneDrive folders into knowledge and add OneDrive tools in chat ([#331](https://github.com/SenteLabsAI/OpenExecutive/issues/331)) ([29d3037](https://github.com/SenteLabsAI/OpenExecutive/commit/29d3037b328b969e833428bb9f6ac3269d5f7d95))
* **knowledge:** sync Confluence spaces into the knowledge base ([#324](https://github.com/SenteLabsAI/OpenExecutive/issues/324)) ([27b44bc](https://github.com/SenteLabsAI/OpenExecutive/commit/27b44bc7baa59e4bc8488e1d8fad1781611bcee9))
* **settings:** show the running version and when a newer release is out ([#323](https://github.com/SenteLabsAI/OpenExecutive/issues/323)) ([5d23f29](https://github.com/SenteLabsAI/OpenExecutive/commit/5d23f299dea5cb786bb5b402ef2ba416565f15b9))


### Fixed

* **ui:** make `npm run lint` real again, package-wide, and enforce it in CI ([#327](https://github.com/SenteLabsAI/OpenExecutive/issues/327)) ([398519f](https://github.com/SenteLabsAI/OpenExecutive/commit/398519f3c53194bf0abb677cf5716858672e3f5f))
* **ui:** make the web app readable and usable on phones ([#335](https://github.com/SenteLabsAI/OpenExecutive/issues/335)) ([3ff5f50](https://github.com/SenteLabsAI/OpenExecutive/commit/3ff5f50d3982e3b0b5a36d0129a6bbc1ebc39523))

## [0.4.5](https://github.com/SenteLabsAI/OpenExecutive/compare/v0.4.4...v0.4.5) (2026-10-01)


### Added

* **agents:** add additional instructions to Agent Council agents ([#308](https://github.com/SenteLabsAI/OpenExecutive/issues/308)) ([4bc9567](https://github.com/SenteLabsAI/OpenExecutive/commit/4bc9567cd1391456b0d03e2bb636bcf9de07c65b))
* **agents:** add Fast, Balanced and Thorough quality presets to the Agent Council ([#309](https://github.com/SenteLabsAI/OpenExecutive/issues/309)) ([58ba2ec](https://github.com/SenteLabsAI/OpenExecutive/commit/58ba2ec105b9cdfd842487b952fc1210669dba9e))
* **agents:** offer Direct, Supportive and Analytical voices in setup and Settings ([#310](https://github.com/SenteLabsAI/OpenExecutive/issues/310)) ([c99d9d1](https://github.com/SenteLabsAI/OpenExecutive/commit/c99d9d1edcc23870ff2c20f108e73e425128fb2e))
* **agents:** open the Agent Council in a simple view ([#311](https://github.com/SenteLabsAI/OpenExecutive/issues/311)) ([4e45588](https://github.com/SenteLabsAI/OpenExecutive/commit/4e45588f4a70507ab3fb8412511d99a669cc1be7))
* **delegation:** draft replies to your inbox and send them on your tap ([#287](https://github.com/SenteLabsAI/OpenExecutive/issues/287)) ([0980b75](https://github.com/SenteLabsAI/OpenExecutive/commit/0980b75774d7b43bd31acccf38deb686703b51d7))
* **delegation:** let team members use Act as me, with their mail private to them ([#320](https://github.com/SenteLabsAI/OpenExecutive/issues/320)) ([4b370b0](https://github.com/SenteLabsAI/OpenExecutive/commit/4b370b0b8e6939c247d5a3541de86617408f7462))
* **knowledge:** put company documents first and list Drive and Notion files ([#306](https://github.com/SenteLabsAI/OpenExecutive/issues/306)) ([7f1acd8](https://github.com/SenteLabsAI/OpenExecutive/commit/7f1acd8dfe0e528d0f79e16551ee1fc34eee3a5c))


### Fixed

* **knowledge:** accept Excel and CSV uploads on the documents page ([#318](https://github.com/SenteLabsAI/OpenExecutive/issues/318)) ([6ae0e6b](https://github.com/SenteLabsAI/OpenExecutive/commit/6ae0e6b8bbca56ef6a3f60e490483598910cf4a4)), closes [#316](https://github.com/SenteLabsAI/OpenExecutive/issues/316)
* **knowledge:** start one sync per double click and report partial sync failures ([#307](https://github.com/SenteLabsAI/OpenExecutive/issues/307)) ([649cdd8](https://github.com/SenteLabsAI/OpenExecutive/commit/649cdd8a85960c76c054712a2773bc8ce64fc50e))
* **slack:** show senders when a thread message goes unanswered ([#319](https://github.com/SenteLabsAI/OpenExecutive/issues/319)) ([6293b6f](https://github.com/SenteLabsAI/OpenExecutive/commit/6293b6f5ed420a43574af67c1c9508182d77c4fe))
* **ui:** pass uploads up to the api's limit through the middleware ([#303](https://github.com/SenteLabsAI/OpenExecutive/issues/303)) ([0977d06](https://github.com/SenteLabsAI/OpenExecutive/commit/0977d06be19494fde2958c5a24bde647cd3c2fd5))


### Changed

* **knowledge:** parse uploaded documents in a short-lived child process ([#305](https://github.com/SenteLabsAI/OpenExecutive/issues/305)) ([cd8b3ec](https://github.com/SenteLabsAI/OpenExecutive/commit/cd8b3ec7209c95bcafbf83693c0e3154a4d892e4))

## [0.4.4](https://github.com/SenteLabsAI/OpenExecutive/compare/v0.4.3...v0.4.4) (2026-09-30)


### Added

* **alerts:** let the principal find and clear alerts off the live board ([#299](https://github.com/SenteLabsAI/OpenExecutive/issues/299)) ([7bee3dc](https://github.com/SenteLabsAI/OpenExecutive/commit/7bee3dc4fa0e4a4c32e3704ccf3ee23e9264001f))
* **attunement:** let people assign a task to a teammate ([#285](https://github.com/SenteLabsAI/OpenExecutive/issues/285)) ([13da433](https://github.com/SenteLabsAI/OpenExecutive/commit/13da433bc6f3ae97e78bb8c90f06bb5e49953447))
* **knowledge:** add the files in chosen Google Drive folders to the knowledge base ([#279](https://github.com/SenteLabsAI/OpenExecutive/issues/279)) ([354ddb4](https://github.com/SenteLabsAI/OpenExecutive/commit/354ddb4c4f1ea66365e0530b583667a16447962d))
* **memory:** let teammates record attributed standing facts ([#280](https://github.com/SenteLabsAI/OpenExecutive/issues/280)) ([ede7b86](https://github.com/SenteLabsAI/OpenExecutive/commit/ede7b86a83275dd973dd7cd454ed0f11d2bf9247))


### Fixed

* **deps:** move the mcp gateway's dependency cutoff past fastembed 0.8.0 ([#288](https://github.com/SenteLabsAI/OpenExecutive/issues/288)) ([8098ed5](https://github.com/SenteLabsAI/OpenExecutive/commit/8098ed552e5b80c50ec3565f4e483921644504ac))
* **integrations:** acknowledge a new email sender only when Gmail authenticated them ([#283](https://github.com/SenteLabsAI/OpenExecutive/issues/283)) ([35e00d3](https://github.com/SenteLabsAI/OpenExecutive/commit/35e00d34771f85d036fc2c8c684d7a5fcffe886d))
* **integrations:** pin the mcp gateway to extensible-mcp with a leaner tool index ([#291](https://github.com/SenteLabsAI/OpenExecutive/issues/291)) ([1a49047](https://github.com/SenteLabsAI/OpenExecutive/commit/1a4904797ffc8c1aa4d947ba9c5e8bd74396f9d2))
* **integrations:** pin the mcp gateway to extensible-mcp with batched embedding ([#290](https://github.com/SenteLabsAI/OpenExecutive/issues/290)) ([5b342bc](https://github.com/SenteLabsAI/OpenExecutive/commit/5b342bc9bc0acff103075f2146511b03d8bc8bd3))
* **knowledge:** share one lean embedding session across chroma collections ([#292](https://github.com/SenteLabsAI/OpenExecutive/issues/292)) ([b05a75b](https://github.com/SenteLabsAI/OpenExecutive/commit/b05a75b5f43fb1f4b619fecb3550ecea9e4c9cfb))
* **mcp:** pin extensible-mcp to the commit that supports mcp 2.x ([#298](https://github.com/SenteLabsAI/OpenExecutive/issues/298)) ([d06bae2](https://github.com/SenteLabsAI/OpenExecutive/commit/d06bae2f4fae1ff16d0b2950d21b64336b89ac71))
* **memory:** keep strangers' email out of decisions under one untrusted-content policy ([#284](https://github.com/SenteLabsAI/OpenExecutive/issues/284)) ([966821a](https://github.com/SenteLabsAI/OpenExecutive/commit/966821aeff3e7162f99704f836f3a6f1aae17c73))

## [0.4.3](https://github.com/SenteLabsAI/OpenExecutive/compare/v0.4.2...v0.4.3) (2026-09-29)


### Added

* **briefing:** feed the principal's live day into the header and the brief ([#263](https://github.com/SenteLabsAI/OpenExecutive/issues/263)) ([7fea2d5](https://github.com/SenteLabsAI/OpenExecutive/commit/7fea2d514c0d6dc4b567b1266a5275d5312318c4))
* **briefing:** ground names and figures in unattended prose before delivery ([#272](https://github.com/SenteLabsAI/OpenExecutive/issues/272)) ([a565c30](https://github.com/SenteLabsAI/OpenExecutive/commit/a565c30634c1a0d2413522f8d724e2283f47fb45))
* **memory:** keep chat corrections as standing facts in prompts ([#270](https://github.com/SenteLabsAI/OpenExecutive/issues/270)) ([4e2a42b](https://github.com/SenteLabsAI/OpenExecutive/commit/4e2a42b8816a3254c7bfbab58058a36e8e185b04))
* **memory:** remember the Drive files a conversation found or read ([#276](https://github.com/SenteLabsAI/OpenExecutive/issues/276)) ([f200cd9](https://github.com/SenteLabsAI/OpenExecutive/commit/f200cd99ceb571681cf4ad8e8319897883de77b5))
* **orchestrator:** tell the executive which systems are connected ([#271](https://github.com/SenteLabsAI/OpenExecutive/issues/271)) ([8c742b3](https://github.com/SenteLabsAI/OpenExecutive/commit/8c742b3c4c7362f1ca16127bd989556cb44d41e5))
* **people:** let the owner confirm and add unknown senders ([#273](https://github.com/SenteLabsAI/OpenExecutive/issues/273)) ([ff693ae](https://github.com/SenteLabsAI/OpenExecutive/commit/ff693ae50cc7a05ddf9d63ea2d57bc727dae82b8))
* **providers:** add LOCAL_REASONING_EFFORT for thinking-only models ([#274](https://github.com/SenteLabsAI/OpenExecutive/issues/274)) ([ed06025](https://github.com/SenteLabsAI/OpenExecutive/commit/ed06025aabf3a3c381a690f13192d0bd2e104904))


### Fixed

* **ui:** show turn progress while the executive is still working ([#261](https://github.com/SenteLabsAI/OpenExecutive/issues/261)) ([29f634b](https://github.com/SenteLabsAI/OpenExecutive/commit/29f634ba9d69b1c91d35230e0e08d3fd3622872c))
* update the Apache license file ([#275](https://github.com/SenteLabsAI/OpenExecutive/issues/275)) ([421db3c](https://github.com/SenteLabsAI/OpenExecutive/commit/421db3c402a652ae9e0693e922f3b4c96283e807))

## [0.4.2](https://github.com/SenteLabsAI/OpenExecutive/compare/v0.4.1...v0.4.2) (2026-09-28)


### Added

* **delegation:** draft replies in your voice from your own Gmail ([#242](https://github.com/SenteLabsAI/OpenExecutive/issues/242)) ([cc2e95f](https://github.com/SenteLabsAI/OpenExecutive/commit/cc2e95f386d3ac1a65ed923a16cac6b2f2e70216))
* **knowledge:** read scanned PDFs on every channel ([#254](https://github.com/SenteLabsAI/OpenExecutive/issues/254)) ([a083f18](https://github.com/SenteLabsAI/OpenExecutive/commit/a083f1851492b529047c1b2ae2b30505a07ac170))
* **providers:** read PDFs through each provider's own file support ([#257](https://github.com/SenteLabsAI/OpenExecutive/issues/257)) ([9e0bbc4](https://github.com/SenteLabsAI/OpenExecutive/commit/9e0bbc4dea179a1342f239572081989c2c523817))
* **ui:** give the settings page a section nav and grouped tools ([#260](https://github.com/SenteLabsAI/OpenExecutive/issues/260)) ([f896562](https://github.com/SenteLabsAI/OpenExecutive/commit/f89656265e9f1bc84de7ed4967cb13ae44a020fc))
* **ui:** make goals quick to add with one required field ([#239](https://github.com/SenteLabsAI/OpenExecutive/issues/239)) ([5219d0a](https://github.com/SenteLabsAI/OpenExecutive/commit/5219d0a84d6691b5e08ff01a7b755961f868dd58))
* **ui:** open workflows on a start-here panel ([#236](https://github.com/SenteLabsAI/OpenExecutive/issues/236)) ([ab37898](https://github.com/SenteLabsAI/OpenExecutive/commit/ab37898471e1cb1d92ee26fd2a8c086899ead18c))


### Fixed

* **delegation:** show your whole writing profile and keep its line breaks ([#252](https://github.com/SenteLabsAI/OpenExecutive/issues/252)) ([3f6ba5b](https://github.com/SenteLabsAI/OpenExecutive/commit/3f6ba5bf7cffb881b15f0ef05524e045e28a17e0))
* **evals:** point make eval and docs at the packaged scenarios ([#240](https://github.com/SenteLabsAI/OpenExecutive/issues/240)) ([a0f31d9](https://github.com/SenteLabsAI/OpenExecutive/commit/a0f31d907f6c68bee27712ebdf56bbea8ea9c329))
* **integrations:** record the inbound email's text in its audit row ([#259](https://github.com/SenteLabsAI/OpenExecutive/issues/259)) ([8d1ca4b](https://github.com/SenteLabsAI/OpenExecutive/commit/8d1ca4b8b55362538bef4676d54d09340c1853bb))
* **orchestrator:** close the paths around the Google Workspace egress gates ([#258](https://github.com/SenteLabsAI/OpenExecutive/issues/258)) ([eb230cc](https://github.com/SenteLabsAI/OpenExecutive/commit/eb230cc759d1cd9eb84ac56a2a88060cb639ef4d))
* **ui:** anchor the auth middleware's path exclusions ([#251](https://github.com/SenteLabsAI/OpenExecutive/issues/251)) ([b90c611](https://github.com/SenteLabsAI/OpenExecutive/commit/b90c611d0889472a35469d81f81ed052cbef2fee))

## [0.4.1](https://github.com/SenteLabsAI/OpenExecutive/compare/v0.4.0...v0.4.1) (2026-09-25)


### Added

* add local login for make dev and link the owner at setup ([#218](https://github.com/SenteLabsAI/OpenExecutive/issues/218)) ([a8efeed](https://github.com/SenteLabsAI/OpenExecutive/commit/a8efeeddf3f969a9c2439ce88f4aca9a644d050f))
* **agents:** add a sales specialist and advice for bootstrapped founders ([#220](https://github.com/SenteLabsAI/OpenExecutive/issues/220)) ([fd7a8aa](https://github.com/SenteLabsAI/OpenExecutive/commit/fd7a8aae60dbb8d68678cee86901fc9775368c97))
* **briefing:** email briefs as a backup and show when one isn't sent ([#226](https://github.com/SenteLabsAI/OpenExecutive/issues/226)) ([71a75c8](https://github.com/SenteLabsAI/OpenExecutive/commit/71a75c818f7bedc526a37c72fb951c77089c6146))
* **chat:** keep answers when an expert fails and show their sources ([#222](https://github.com/SenteLabsAI/OpenExecutive/issues/222)) ([90ca2b2](https://github.com/SenteLabsAI/OpenExecutive/commit/90ca2b2d3c708ef160a3b049c99d584e74add4c5))
* **core:** add workspace settings for your time zone and a solo mode ([#221](https://github.com/SenteLabsAI/OpenExecutive/issues/221)) ([345a91a](https://github.com/SenteLabsAI/OpenExecutive/commit/345a91a65f36c713280878337dee04a0e62f6867))
* **goals:** track your goals and dated commitments in solo mode ([#228](https://github.com/SenteLabsAI/OpenExecutive/issues/228)) ([242af54](https://github.com/SenteLabsAI/OpenExecutive/commit/242af54c771de5a593421ae8b79e91ce8fbf541e))
* **onboarding:** ask what your role is when you use Open Executive just for yourself ([#230](https://github.com/SenteLabsAI/OpenExecutive/issues/230)) ([5dc3a43](https://github.com/SenteLabsAI/OpenExecutive/commit/5dc3a438694000c9373008ca54757afbde602c7b))
* **orchestrator:** work for one person in solo mode ([#225](https://github.com/SenteLabsAI/OpenExecutive/issues/225)) ([1c35275](https://github.com/SenteLabsAI/OpenExecutive/commit/1c35275d306ae684edeba329ed422f737b4d5bc7))
* **people:** keep contacts apart from your team and act on mail you forward ([#233](https://github.com/SenteLabsAI/OpenExecutive/issues/233)) ([1bf703d](https://github.com/SenteLabsAI/OpenExecutive/commit/1bf703d17e191e093bff6c388628ff511bfeba5d))
* **ui:** add a setup status page that tests each part of the install ([#219](https://github.com/SenteLabsAI/OpenExecutive/issues/219)) ([a95f924](https://github.com/SenteLabsAI/OpenExecutive/commit/a95f924dd54813c708d279419f0654c6f5810e33))
* **ui:** describe Just me for any role, not only someone running a business ([#234](https://github.com/SenteLabsAI/OpenExecutive/issues/234)) ([7d97b8d](https://github.com/SenteLabsAI/OpenExecutive/commit/7d97b8d006f6fd01df2e3d64f194f110ca4c2040))
* **ui:** set up and run Open Executive just for yourself ([#224](https://github.com/SenteLabsAI/OpenExecutive/issues/224)) ([bf3670a](https://github.com/SenteLabsAI/OpenExecutive/commit/bf3670a882418ee1abe14bcfba0cee3559c0188f))
* **workflows:** add a weekly review and a daily top three ([#232](https://github.com/SenteLabsAI/OpenExecutive/issues/232)) ([62b283f](https://github.com/SenteLabsAI/OpenExecutive/commit/62b283f2bcd4399eef861e7df39ef486ef59a5cc))


### Fixed

* hold escalations, allow cancel, and keep roster edits owner-only ([#216](https://github.com/SenteLabsAI/OpenExecutive/issues/216)) ([4975dff](https://github.com/SenteLabsAI/OpenExecutive/commit/4975dfffc9bedadf0d94b0efaee4c18fcf2a6566))
* **people:** stop teammates taking over the owner's entry ([#227](https://github.com/SenteLabsAI/OpenExecutive/issues/227)) ([9325113](https://github.com/SenteLabsAI/OpenExecutive/commit/9325113ea395fa2d78a3015e4284e1ce3f2b0354))
* **scheduler:** run check-ins, chase idle initiatives and honour brief channels ([#223](https://github.com/SenteLabsAI/OpenExecutive/issues/223)) ([2a31596](https://github.com/SenteLabsAI/OpenExecutive/commit/2a3159653750702709f36f0d4e891cf3d1a95422))

## [0.4.0](https://github.com/SenteLabsAI/OpenExecutive/compare/v0.3.2...v0.4.0) (2026-09-24)


### Added

* **artifacts:** deliver artifacts by message link or email attachment ([#209](https://github.com/SenteLabsAI/OpenExecutive/issues/209)) ([212cfaf](https://github.com/SenteLabsAI/OpenExecutive/commit/212cfafc2c2e7a6cc9cf734581d7dc65b05e59f8))
* **artifacts:** publish, reread and revise artifacts in html, docx, xlsx or links ([#207](https://github.com/SenteLabsAI/OpenExecutive/issues/207)) ([066abd3](https://github.com/SenteLabsAI/OpenExecutive/commit/066abd320928397cf1044ce7a5704de1fd5c4514))
* **knowledge:** make chat-proposed playbooks drafts a person approves ([#208](https://github.com/SenteLabsAI/OpenExecutive/issues/208)) ([b775dea](https://github.com/SenteLabsAI/OpenExecutive/commit/b775deac7231b779830d1939499edaead3caf689))
* **scheduler:** add a global pause for the executive's autonomous work ([812a39e](https://github.com/SenteLabsAI/OpenExecutive/commit/812a39ee220d639c33d7006c1be2c9e461cfa903))
* **ui:** add a vitals panel to the Pulse heartbeat card ([#203](https://github.com/SenteLabsAI/OpenExecutive/issues/203)) ([4101207](https://github.com/SenteLabsAI/OpenExecutive/commit/4101207b487cc5718ef451b0e330998cd9e0772f))
* **ui:** manage skills as playbooks on the Workflows page ([#202](https://github.com/SenteLabsAI/OpenExecutive/issues/202)) ([4691e48](https://github.com/SenteLabsAI/OpenExecutive/commit/4691e489c520323acd18a43a2c2722a0dff6d11d))
* **ui:** rename Artifacts to Documents for users and the Executive ([#214](https://github.com/SenteLabsAI/OpenExecutive/issues/214)) ([67ee80d](https://github.com/SenteLabsAI/OpenExecutive/commit/67ee80d6bdbecf8d36be1498b595317d8a2e83c6))
* **ui:** share one sidebar with a short recent-chats list on every page ([#195](https://github.com/SenteLabsAI/OpenExecutive/issues/195)) ([59b7d35](https://github.com/SenteLabsAI/OpenExecutive/commit/59b7d35813e26ac123f72be4fc1c72318a6f1d94))
* **ui:** show every peer-memory note in a scrollable People tab ([#201](https://github.com/SenteLabsAI/OpenExecutive/issues/201)) ([daabb99](https://github.com/SenteLabsAI/OpenExecutive/commit/daabb99c5ea92fefd9dfe5e9eda813f12b657d77))
* **workflows:** confirm a workflow's first write to a new target ([#199](https://github.com/SenteLabsAI/OpenExecutive/issues/199)) ([d63d11d](https://github.com/SenteLabsAI/OpenExecutive/commit/d63d11dcb570750ee43f50628324c8579597f197))
* **workflows:** have workflows follow playbooks ([#206](https://github.com/SenteLabsAI/OpenExecutive/issues/206)) ([1c61e18](https://github.com/SenteLabsAI/OpenExecutive/commit/1c61e187005c9dc5d43bf0160e9334de88b00e64))
* **workflows:** let workflow steps use tools ([#193](https://github.com/SenteLabsAI/OpenExecutive/issues/193)) ([429aeda](https://github.com/SenteLabsAI/OpenExecutive/commit/429aeda507373e3536313c25f2793f7983740900))


### Fixed

* **api:** check session ownership on every per-session route ([#197](https://github.com/SenteLabsAI/OpenExecutive/issues/197)) ([cf61609](https://github.com/SenteLabsAI/OpenExecutive/commit/cf61609ff8a3bb44879e365c232f24ab3a254b83))
* **api:** remove the unauthenticated /debug/last-turn endpoint ([#200](https://github.com/SenteLabsAI/OpenExecutive/issues/200)) ([112486d](https://github.com/SenteLabsAI/OpenExecutive/commit/112486dfc6d560e3695d575df6f1a50ad1c894fa))
* **ui:** call the Jobs page "Workflows" ([#194](https://github.com/SenteLabsAI/OpenExecutive/issues/194)) ([d3e48cb](https://github.com/SenteLabsAI/OpenExecutive/commit/d3e48cbc9558f6eab97d07cc1145ff317918adec))
* **ui:** compare complete days only in the heartbeat trend ([#204](https://github.com/SenteLabsAI/OpenExecutive/issues/204)) ([f4a68b6](https://github.com/SenteLabsAI/OpenExecutive/commit/f4a68b60092e08365ad267c11d2fdf135ebd6b34))


### Changed

* **core:** parallelize unit tests with pytest-xdist ([#213](https://github.com/SenteLabsAI/OpenExecutive/issues/213)) ([8b9a822](https://github.com/SenteLabsAI/OpenExecutive/commit/8b9a82289ccba4feadf9b09b62597e3be15b0e1f))


### Documentation

* **release:** document forcing a version with Release-As ([e71a025](https://github.com/SenteLabsAI/OpenExecutive/commit/e71a025af7bc8ea4848a8c428da4b4570f4498e1))

## [0.3.2](https://github.com/SenteLabsAI/OpenExecutive/compare/v0.3.1...v0.3.2) (2026-09-23)


### Added

* **ui:** add an assistant-led workflow wizard and compact the jobs catalog ([#189](https://github.com/SenteLabsAI/OpenExecutive/issues/189)) ([c52b96c](https://github.com/SenteLabsAI/OpenExecutive/commit/c52b96c551143246e15fc938806f9fe9b6975de9))


### Fixed

* **ui:** validate check-in cadences and clear emptied leave dates ([#191](https://github.com/SenteLabsAI/OpenExecutive/issues/191)) ([5940557](https://github.com/SenteLabsAI/OpenExecutive/commit/594055792c346622fb174d65164c67cc77e346bd))

## [0.3.1](https://github.com/SenteLabsAI/OpenExecutive/compare/v0.3.0...v0.3.1) (2026-09-23)


### Added

* **chat:** suggest a follow-up in the composer ([#182](https://github.com/SenteLabsAI/OpenExecutive/issues/182)) ([7f7c1c1](https://github.com/SenteLabsAI/OpenExecutive/commit/7f7c1c1e2304c7333f83282fdcfb544f54fb47f0))
* **ui:** group council model picker by provider ([#186](https://github.com/SenteLabsAI/OpenExecutive/issues/186)) ([8b3fb2f](https://github.com/SenteLabsAI/OpenExecutive/commit/8b3fb2fdf531eab1687443b99aa7f439c5dfd16f))


### Fixed

* **memory:** quote extraction and open loops from the speaker's own words ([#187](https://github.com/SenteLabsAI/OpenExecutive/issues/187)) ([100f7d9](https://github.com/SenteLabsAI/OpenExecutive/commit/100f7d9ba07de8ce06a8a0434815f173a39271ee))
* **memory:** record only the person's own words in peer memory ([#185](https://github.com/SenteLabsAI/OpenExecutive/issues/185)) ([c32cf49](https://github.com/SenteLabsAI/OpenExecutive/commit/c32cf49c43137d20b325a29e2f576e1cda6e7fa9))

## [0.3.0] - 2026-09-23

### Added
- **Attunement: the Executive follows up on what people owe** (#175). When
  anyone on the roster commits to something in chat ("I'll send the vendor
  quote Thursday"), asks for something, or the principal says a teammate will
  do something, it becomes an open loop. Loops come due, get chased by the
  nudge engine through the usual routing and outbound checks, and close when
  their owner says it's done. The Executive can list them ("what is Sara
  waiting on?") and close one on request. Each person's page lists their open
  loops with Mark done. Every chat message now records who actually sent it,
  so nothing an outsider writes is read as someone on the roster.
- **👍/👎 on replies** (#175), in the main chat and the Ask OE panel.
- **Attunement: learning which proactive messages land** (#176). Every
  proactive DM (nudges, follow-ups, reflection, research and alert-review
  messages) is resolved as replied, acted on, ignored after 72 hours, or void
  when it stopped mattering. Credit only goes to the person who acted. A kind
  of nudge a person's last five resolved sends all went unanswered on ranks
  last for them on a longer cooldown until they answer one. The morning
  reflection gets a "What lands" summary, and each person's page a "How they
  respond" card.
- **Attunement: per-person working style** (#177). Up to four short rules on
  how to write replies for each person ("lead with the recommendation, then
  the numbers"), learned only from their own messages and 👍/👎 and pinned
  into their own conversations. Rules are checked before they are stored and
  every time they are used, and must be about how replies read, never an
  action. A "How I work with them" card lets the principal or the person
  edit, lock or reset them.
- New settings, all with defaults: `ATTUNEMENT_*` in `.env.example`.
  `ATTUNEMENT_ENABLED=false` turns off open-loop tracking and style learning;
  the outcome ledger has no switch and always records. None of it needs
  Honcho.

## [0.2.2] - 2026-09-22

### Changed
- **The MCP gateway runs a pinned extensible-mcp commit.** It was launched from
  the repo's default branch, so every container start ran whatever that
  branch held that day: a versioned image did not pin its gateway, rolling
  back an image did not roll the gateway back, and a start without network
  failed. The gateway and the image's pre-warm now launch the same commit
  with the same `--exclude-newer` cutoff, which also freezes extensible-mcp's
  own dependencies (uvx re-resolved those against PyPI on every start), and a
  unit test keeps the two in step. An image whose pre-warm succeeded now
  starts the gateway without network; the pre-warm is still best-effort, so
  a build during a GitHub outage ships an image that fetches it at first
  start. Updating the gateway is a deliberate bump of the commit and cutoff.

### Fixed
- **The compose health check no longer fails on a healthy API.** It runs
  `curl -f http://localhost:8000/health` inside the API container, but the
  image never installed `curl`, so the check failed on every run and compose
  reported a working API as unhealthy. The API image now includes `curl`.
- **The People tab shows the newest notes about a person** (#174). Its
  "recent" list and "learned" date asked Honcho for conclusions with
  `reverse=True`, which returns the oldest page, so a person's correction
  made in chat never appeared there. It now reads the newest page.

## [0.2.1] - 2026-09-22

### Changed
- **The API image installs the CPU-only build of torch.** torch is only
  present because `sentence-transformers` needs it, and the container runs on
  CPU hosts, but the default Linux wheel is the CUDA build and pulled in
  nineteen packages the image never used — fifteen `nvidia-*` libraries,
  three `cuda-*` shims and triton, about 2.2 GB of compressed wheels. torch
  now resolves from PyTorch's CPU index (2.13.0 → 2.14.0+cpu on Linux, plain
  2.14.0 on macOS, both from that index) and the Dockerfile installs from the
  lock with `uv sync` instead of an exported requirements file, so each
  package comes from the index the lock names. Expect the API image to shrink
  by several GB and cold builds and pulls to get much faster. `uv sync` gets
  the same wheels locally; a GPU deployment would need to override the index,
  and a plain `pip install` of the package (which ignores uv sources) still
  gets the CUDA build.

## [0.2.0] - 2026-09-22

### Security
- **The sign-in allow-list is now the union of `ALLOWED_EMAILS` and the People
  roster, not the roster alone** (#132). The UI previously treated the roster
  as authoritative as soon as it held one email, so any Person row with an
  address silently disabled `ALLOWED_EMAILS` — a fixture load, which wipes
  `people` and inserts its own addresses, could lock the configured operator
  out of their own instance. **This widens access on upgrade:** every address
  still sitting in `ALLOWED_EMAILS` regains sign-in even if that person is not
  on the roster, so audit the env var before deploying. Removing someone now
  means removing them from *both* the roster and `ALLOWED_EMAILS`. The
  `authorized` callback's fail-open also narrows: it used to admit any valid
  session whenever the roster fetch failed, and now admits only a session that
  is not in `ALLOWED_EMAILS` and whose roster membership is unreadable.
- `packages/ui`: force `lodash-es` to 4.18.1 via an npm `overrides` entry
  (GHSA-r5fr-rjxr-66jc code injection in `_.template`, GHSA-f23m-r3pf-42rh
  prototype pollution in `_.unset`/`_.omit`). The vulnerable 4.17.23 was pinned
  exactly by `chevrotain@11.1.2` underneath `mermaid@12.0.0`, and no mermaid
  release moves off it.

### Removed
- **Talent / executive search.** The whole vertical is gone: the `talent`
  specialist, `openexecutive/talent/` (engagements, candidates, offers, the
  ChromaDB matching graph), its 21 REST routes, 12 chat tools, 4 MCP tools and
  the `/talent` UI, plus the five recruiting workflows (`candidate_screen`,
  `candidate_outreach`, `interview_coordination`, `reference_check`,
  `offer_approval`). The `chro` specialist and its `comp_refresh` /
  `org_design` / `performance_review` / `exec_search_brief` workflows are
  unchanged — `exec_search_brief` is an advisory hiring brief, not pipeline.
- **Staff onboarding.** `openexecutive/staff_onboarding/` (templates, per-hire
  plans, tasks), its REST routes and 8 chat tools, the `new_hire_onboarding` and
  `role_onboarding` workflows, the `/staff-onboarding` UI, and the
  `onboarding_ramp` / `onboarding_kickoff` / `onboarding_checkin` scheduler
  kinds. **The company-setup wizard (`/onboard`) is untouched** — it is a
  different subsystem that happens to share the word.
- `GET /today` no longer returns the `talent` or `onboarding` fields, and the
  per-turn chat briefing no longer includes their digests.

  Existing SQLite tables (`engagements`, `candidates`, `offers`,
  `onboarding_templates`, `onboarding_plans`, `onboarding_tasks`) are **not
  dropped** — nothing reads them, and a blank client slot still wipes them so
  candidate data cannot cross slots. Pending talent reminders the removed
  workflows had scheduled on the principal's DM channel are cancelled by a
  one-time startup sweep (`cancel_orphaned_talent_reminders`, recorded in the
  new `app_migrations` table); the sweep can be deleted in the release after
  next.

### Changed
- **The chat turn ceiling is now 300s (360s with Committee review)**, up from
  120s/180s: deep multi-specialist turns were being cut off mid-answer. A
  ceiling this generous is only reasonable because a turn can now be ended by
  the user, so the two changes ship together. The onboarding interview, which
  previously borrowed `CHAT_STREAM_TIMEOUT_S`, gets its own
  `INTERVIEW_TIMEOUT_S` (still 120s) — it retries twice, so inheriting the new
  ceiling would have meant a 10-minute hang before the wizard surfaced a
  timeout.

### Fixed
- **A turn broken off early is no longer missing from the next turn's
  context.** On the disconnect and timeout paths the route persisted the
  partial turn to SQLite, but the Executive's post-turn block — which mirrors
  it into the live in-memory session — was skipped, and a cached session never
  re-reads its history from the DB. The next turn in the same process then
  prompted as though the turn had never happened, while a page reload showed
  it. The route now mirrors the turn itself on every broken-out path.
- **The UI proxy now forwards client disconnects upstream.** `signal:
  req.signal` was missing from the backend proxy's `fetch`, so the API never
  saw `http.disconnect` and its `request.is_disconnected()` check could not
  fire in production: closing a tab left the turn running to completion against
  Anthropic and the partial reply was never saved.
- **A disconnected turn no longer keeps working after the client is gone.**
  The SSE driver races the stop switch with `asyncio.wait`, which — unlike the
  `asyncio.wait_for` it replaced — does not cancel its futures when the task
  awaiting it is cancelled. Since Starlette cancels the response body on
  `http.disconnect`, the in-flight step is now cancelled in a `finally`, so a
  closed tab cannot leave a specialist or tool round running with no deadline
  and no persistence.

### Added
- **Versioned container images on GitHub Container Registry** (#142). Every
  push to `main` publishes `ghcr.io/sentelabsai/openexecutive-api:main` and
  `…/openexecutive-ui:main`; pushing a `vX.Y.Z` git tag publishes `X.Y.Z`,
  `X.Y` and `latest`. Deployments can pull a pinned version instead of
  building from source. See `docs/deployment.md` → Images.
- **Stop button in chat.** A reply can now be halted mid-stream, from the main
  chat composer and the Ask OE side panel (Escape works too). Whatever the
  Executive had written is kept, persisted and marked *Stopped by you*, so a
  truncated answer is not read back as a complete one after a reload. The
  client mints a `client_turn_id` and sends it with the turn; `POST /chat/stop`
  halts it. Keying on a client-minted id is what makes the button live from the
  moment Send is pressed — the server spends several seconds fetching context
  before the response stream exists, and a stop inside that window costs
  nothing because no model call has been made yet. An unknown id and another
  caller's turn both return 404, so the endpoint cannot be used to probe which
  turns are live.
- **Conversational onboarding.** `/onboard` now opens with "tell me about your
  company" instead of a 12-step form. The user writes a paragraph (and can
  attach a deck, one-pager or brief), the new `onboarding_interviewer` agent
  asks up to 8 clarifying questions, then drafts a company profile, leadership
  roster and department list that the user edits inline and saves. The draft
  review reuses the `/company-profile` section editors, extracted to
  `components/company-profile/ProfileSections.tsx`, so the editing surface is
  the same one the user gets permanently afterwards. New endpoints:
  `POST /onboard/interview/{start,message,draft,commit}` and
  `GET /onboard/interview/{session_id}`.

  Design notes: the interview never writes — `POST /onboard/interview/commit`
  is the single write, ordered so a rejected save leaves the draft editable
  and retryable. Departments are reconciled **additively** (matched ones
  updated, new ones created, none ever deleted), unlike the fixture loader
  which wipes the table and would destroy the eight defaults' `specialist_key`
  wiring. Exactly one person is marked principal and gets `WILDCARD`
  authority; no contact details are imported. Every failure path is asserted
  not to echo the user's input, because these transcripts carry ARR, burn and
  runway. The step-by-step wizard remains at `/onboard?mode=form` and still
  backs the `openexecutive onboard` CLI.
- **Research watch policy grounds in departments and recent decisions, and
  routes to department heads.** Departments gain a `watched_entities` list
  (`PATCH /departments/{slug}`, edited one per line on the department page).
  Named there, an entity is strong grounding for the research watch policy —
  like a profile vendor or ticker — so a proposal about it can be added on
  its own, and the watch is inserted with `route_to_department` /
  `route_to_person_id` (the head). Those columns now actually route: every
  watch alert carries the department's head and a `department:<slug>` tag,
  so it queues on the head's briefing instead of the principal's. Charter
  scope phrases and goal key results ground suggestions only. Suggestions in
  a department's area go to its head as one "Watch suggestions for
  <Department>" card per run (refreshed in place, re-issued weekly after it
  is handled; the principal when the department has no head), and the
  principal's pile-up nudge counts only their own. The ten most recent
  episodic decisions from the last 90 days are rendered to the research
  council and add a point to a proposal whose entity they name (with the
  decision's department as a routing hint). The research fingerprint tracks
  department watch interests and the decisions that name a known entity, so
  a new watched entity or a relevant decision triggers the next scan.
  `/watchlist` shows "for: <department>" on routed rows.
- **Watch proposals are linked to their evidence, and profile entries ground
  by name.** `propose_watch` now requires `finding_index`, and when the model
  omits it the policy links the finding that cites the source itself instead
  of rejecting the proposal for lack of evidence. Profile competitor / vendor
  / ticker entries and department watched entities are parsed to their names
  ("Tesla (TSLA) — Model Y…" grounds as Tesla plus the ticker TSLA; "GM /
  Chevrolet (…)" as both), so short names such as BYD, GM or Kia match and
  the description text can no longer stand in for the entity.
- **Research watchlist policy — grounded watches go straight in, uncertain
  ones become suggestions.** The research council's watchlist pass no longer
  adds watches itself; its only tool is `propose_watch`, and deterministic
  policy (`monitoring.research.watch_policy`) decides from company data. A
  proposal tied to a named competitor, vendor, ticker, initiative or
  priority (the profile gains `vendors` and `tickers` for this) and
  corroborated (own source, high-confidence finding, consensus,
  the policy's own track record) is added on its own — quietly: daily
  cadence, medium severity floor, a keyword trigger for feeds, 5 % for
  stocks — and shows up in the brief's "handled overnight" block as
  *watching*. Anything the Executive is not sure about lands as a dry-run
  **suggestion** (polls, never alerts) in a "Suggested by the Executive"
  section on `/watchlist` with Approve / Decline (reason: not relevant, too
  noisy, wrong source); the morning brief mentions the pending count in one
  line, and a single nudge alert fires only once ≥3 suggestions have waited
  ≥7 days. Declines are remembered by target and enforced in the tool
  handler, so a declined source is never re-proposed under a new slug;
  "Stop watching…" on a research-added card, `remove_watchlist_entry` and
  `DELETE /watchlist/{slug}?reason=` on research rows record one too.
  Approvals, declines, expiries and auto-disables feed the policy's history
  and the research turn ("stock watches grounded in a competitor: 4
  approved / 1 declined"). Research-added watches retire themselves: the
  scheduler sweep disables one that fired ≥5 alerts with ≥2 dismissed and
  low trust, or one with 3 consecutive poll failures (audited; re-enable
  from `/watchlist`; silence alone never retires a watch).
  Endpoints: `POST /watchlist/{slug}/approve`, `POST /watchlist/{slug}/decline`.
  Settings: `WATCHLIST_RESEARCH_MAX_DIRECT_ADDS=2`,
  `WATCHLIST_RESEARCH_MAX_PROPOSALS=2`, `WATCHLIST_MAX_ENABLED=40`,
  `WATCHLIST_PROPOSAL_TTL_DAYS=14`.
- **Self-maintaining alert feed.** Alerts get a per-category time-to-live
  (`ALERT_TTL_DAYS_ACTION=14`, `ALERT_TTL_DAYS_MONITORING=3`); a scheduler
  sweep expires past-TTL rows (audited, reversible via
  `POST /alerts/{id}/reopen`) and every surface reads the same live view.
  A repeat of an open alert with the same `(source, dedup_key)` now
  coalesces into the existing card (`occurrence_count`, `last_seen_at`)
  instead of stacking, and only re-pings when severity rose to high/urgent;
  monitoring alerts carry a stable `watch:<slug>` key so one watch means
  one card. A distinct `resolved` status keeps Executive closes separate
  from `ack` (user approved).
- **Executive alert review** (`alert_review_scan`, every 6 h and right before
  the morning brief): re-examines each open alert with evidence — newer
  signals from the same watch, related alerts, activity since, the roster
  with SLAs, department authority — and, through deterministic policy,
  routes + DMs the owner (`propose_via_alert` for propose-only departments),
  nudges, escalates to the principal with a deadline, drafts an artifact,
  suggests a workflow, folds duplicates, or resolves with evidence (high
  confidence only, citing a server-minted evidence ref — free text never
  closes a card; otherwise annotates "likely stale"). Alert text is rendered
  as inert data inside the review prompt (injection boundary); board / comp /
  legal matters only ever go to a scope-holder or the principal and keep
  their text; route/escalate are idempotent across passes; DMs carry an
  "[Alert review] Re: …" header. Capped per pass
  (`ALERT_REVIEW_MAX_MOVES_PER_SCAN`), single-flight, off for every caller
  with `ALERT_REVIEW_ENABLED=false`, every move audited with its evidence and
  prior state, every close reversible. `POST /alerts/review` runs it on
  demand.
- Briefing cards read as decisions: what changed since you last looked, the
  recommended move as the primary control, why-now / due chips, provenance
  (age, seen ×N), "N folded in", a "Handled overnight" rail with Undo, an
  "Executive handled N overnight" pill, a capped "Needs you" list with
  Show more, "Dismiss older than 7 days" (explicit ids), "Re-check
  relevance", and "Mute this topic" on dismiss.
- `POST /alerts/bulk-ack`, `POST /alerts/{id}/reopen`, `POST /alerts/review`.
- Dismissing a watch-sourced alert lowers that watch's `trust_score` (and
  bumps `dismiss_count`); approving recovers it. Trust now discounts the
  ranking and is shown to the review as evidence.

### Changed
- **"Handled overnight" now says what the Executive actually did, and says
  it with some pride.** The briefing rail no longer lists the review's
  `changed` verdict (an "Updated '<old headline>' — …" row): that rewrite
  leaves the alert open in "Needs you", where the card already shows the
  note, so the row double-reported it and called it done. Rewritten items
  now render in the morning brief and end-of-day digest as a REWRITTEN block
  under "what changed" (`brief_state.rewritten_since`), and a rewrite alone
  still un-suppresses the brief. Each remaining `/today.handled_overnight`
  row is structured (headline, target, detail, outcome, evidence_ref,
  event_type, and the alert's `status` now) instead of one truncated
  sentence; routed / nudged audit summaries name the person rather than
  "person 12", and the nudge bookkeeping marker is stripped for display.
  The rail is now one line by default — a count-only first-person heading
  ("Since your last brief: N off your plate, N in others' hands, N waiting
  on you", plus drafts / suggestions / watch changes / other moves / back
  on your plate when present) — with the rows behind a "details"
  disclosure, and nothing at all on a night with nothing handled. The
  grouping and summary logic lives in `packages/ui/src/lib/handled.ts`
  and is covered by `npm test`. Expanded, rows read first-person
  ("Resolved *X* — evidence", "Dismissed *X* as stale — …", "Handed *X* to
  Dana Kim", "Chased Dana Kim on *X*"), escalations first, one row per
  alert, every row linking its evidence to a pre-filtered `/audit` (the
  audit page now reads `event_type` / `q` from the query string) and a
  still-open row jumping to its card. Undo is only offered while the close
  still stands; a close already undone shows "Reopened" after a reload.
- **Specialists are told what departments watch.** The research context
  every specialist receives now carries a `DEPARTMENT WATCH INTERESTS`
  block (each department's watched entities), and the grounding rule
  admits a department interest or a company named in a recent decision.
  A Finance head who lists Brex now gets Brex findings; before, the
  specialists were never told and their grounding rule dropped them. The
  per-specialist finding cap is enforced in the tool schema and the
  parser, not only in prompt text.
- **The research run has its own controls.** `RESEARCH_WEB_SEARCH_MAX_USES`
  (default 3) caps searches per specialist independently of the chat knob;
  `RESEARCH_SPECIALISTS` picks which of the seven specialists run; the
  routing pass can no longer start a workflow (`run_workflow` is withheld,
  `suggest_workflow` remains); the periodic run's default interval moves
  from 120 to 360 minutes.
- **Web search reaches every OpenRouter model.** The provider feature gate
  stripped the web-search tool for non-Claude models, so a research
  specialist or the Executive pinned to Gemini, GPT, Llama, DeepSeek or
  Grok ran without search (and the research prompt then told it to emit
  nothing). The tool is now kept for any OpenRouter model and replaced by
  OpenRouter's own `openrouter:web_search` server tool (the deprecated web
  plugin is no longer used); only a self-hosted OpenAI-compatible backend
  still strips it. The server tool carries the same contract as
  Anthropic's: the model decides when to search, `max_uses` caps searches
  server-side, the domain allow/block lists apply, and the search count is
  reported, so `RESEARCH_WEB_SEARCH_MAX_USES` and `WEB_SEARCH_MAX_USES`
  mean the same thing on both deployment types.
- **Per-run watch budgets go to the strongest proposals.** The policy
  classifies every proposal first and applies them by tier (direct adds
  before suggestions) and descending score, so when the model files more
  candidates than the budgets or the ceiling allow, a better-grounded
  proposal filed later no longer loses its slot to weaker ones filed
  earlier, and a duplicate target keeps its strongest filing.
- **Every model call is recorded.** Research specialists, the research
  routing and watchlist passes, triage and the chat memory extractor now
  write the same `cache_event` audit row the Executive's chat turns always
  did (tokens, cache hits, cost, and the server-side web searches the call
  made). A research run's result and its `watchlist_research_periodic_ran`
  audit row carry a `usage` block summing its calls per source, and
  `GET /audit/usage` (and the usage page) gain a by-source breakdown.

### Removed
- **The xcrawl scrape service and everything that depended on it.** The
  research run no longer has a post-dedup verify pass or an optional
  read-before-cite scrape loop, and the watch policy no longer scores a
  "verified" point; the `XCRAWL_*`, `EXTERNAL_RESEARCH_VERIFY_*`,
  `RESEARCH_AGENTIC_*`, `RESEARCH_SCRAPE_*` and `RESEARCH_LOOP_*` settings
  are gone (a deployment that still sets them is unaffected). Every
  watchlist fetch is the keyless, SSRF-guarded httpx fetcher: a page watch
  written under the old `fetch: xcrawl` marker re-captures its baseline on
  the next poll without reporting a change, and an `rss` target that is not
  a feed becomes a `page_watch` when the page already fetched by the feed
  check has readable text (otherwise it is rejected, as before).

### Changed
- The research routing pass no longer carries the watchlist write tools
  (`add_watchlist_entry`, `tune_watchlist_entry`, `remove_watchlist_entry`):
  every watch a research run creates goes through the watchlist policy.
  `tune_watchlist_entry` refuses `mode` / `enabled` changes on a pending
  suggestion, URL targets are SSRF-checked at insert time for every kind,
  and deleting a watch now removes its signal history in the same
  transaction (the foreign key previously made any polled watch
  undeletable).
- Watchlist rows carry an `origin` (`manual` | `executive` | `research` |
  `research_proposed`); the research skip-if-unchanged fingerprint hashes
  only enabled, active rows so approving or declining a suggestion never
  triggers a fresh 7-specialist run; the research turn shows each watch's
  origin, fired/dismissed counts and trust, plus declined targets.
- Daily briefs are bounded to "since the last delivered brief": what's new,
  what the Executive handled overnight, who we're waiting on, one top call,
  and a one-line carried-over count. An unchanged day sends
  "Nothing new since yesterday's brief — N items still waiting on you." and
  skips the model call (`PRINCIPAL_BRIEF_SUPPRESS_UNCHANGED`; `force_full`
  on a manual run bypasses it). The EoD digest now excludes monitoring noise.
- The daily reflection sees yesterday's standup and is told not to repeat
  it; the watchlist research council's forced re-run moves from daily to
  weekly (`WATCHLIST_RESEARCH_MAX_STALENESS_HOURS=168`); stalled-workflow
  nudges stop after `NUDGE_MAX_PER_SCOPE=3` per item.
- Alerts created by the Executive's `create_alert` tool now land with their
  `routed_to_person_id` and `department:<slug>` tag (previously every
  triage-born alert fell to the principal as "unrouted").

### Upgrading
- All schema changes are additive columns with defaults (`alerts` table;
  `watchlist.origin`, plus two new tables `watchlist_declines` and
  `watchlist_policy_outcomes`); rolling the image back is safe. No config
  changes are required.
- The research council now adds a watch on its own only when it is grounded
  in your company data. Name your vendors and tickers on the Company
  Profile page ("External Dependencies") so status pages and filings for
  them land without asking; everything else arrives as a suggestion on
  `/watchlist`. Existing watches are untouched (`origin=manual`) and never
  auto-disabled.
- After upgrading, the first scheduler sweep expires alerts past their TTL
  (audited as `alert_sweep`, reversible with `reopen`); raise
  `ALERT_TTL_DAYS_*` (or set `0`) beforehand to keep an old backlog. The
  review job starts acting within `ALERT_REVIEW_MIN_AGE_HOURS` (2 h) — set
  `ALERT_REVIEW_ENABLED=false` to turn it off, or
  `ALERT_REVIEW_MAX_MOVES_PER_SCAN=0` to keep it annotate-only.
- Briefs get shorter and send a one-liner on unchanged days
  (`PRINCIPAL_BRIEF_SUPPRESS_UNCHANGED=false` restores daily full briefs).
- `docker/docker-compose.yml` now binds the API to `127.0.0.1:8000` instead of
  every host interface. The UI reaches the API over the compose network, so
  nothing in the stack needed the public port. If you were calling `:8000`
  directly from another host, put a reverse proxy in front of it and set
  `BACKEND_SHARED_SECRET` and `OE_PUBLIC_DEPLOYMENT=1`.

## [0.1.0] - 2026-06-30

Initial public release.

### Added
- Multi-agent "Executive" system: a single coherent executive persona backed by
  eight specialist sub-agents, powered by the Anthropic Claude API.
- Python backend (`packages/core`) — FastAPI service, orchestrator, specialist
  agents, ChromaDB-backed RAG, CLI, and prompt-caching layer.
- Next.js 15 web UI (`packages/ui`), including the static `/architecture` page.
- Curated MBA knowledge base (`knowledge/`) and eval suite (`evals/`).
- Optional integrations: Slack, Discord, and email.
- Docker deployment configuration.
- Open-source project setup: Apache-2.0 license, contribution guide, code of
  conduct, security policy, issue/PR templates, and CI.

[0.3.0]: https://github.com/SenteLabsAI/OpenExecutive/compare/v0.2.2...v0.3.0
[0.2.2]: https://github.com/SenteLabsAI/OpenExecutive/compare/v0.2.1...v0.2.2
[0.2.1]: https://github.com/SenteLabsAI/OpenExecutive/compare/v0.2.0...v0.2.1
[0.2.0]: https://github.com/SenteLabsAI/OpenExecutive/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/SenteLabsAI/OpenExecutive/releases/tag/v0.1.0
