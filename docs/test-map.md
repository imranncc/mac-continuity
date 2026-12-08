# Decision and test map

Choose a design question below. The left link opens its rationale. The right links open the corresponding test methods. The [evidence report](evidence.md) explains what ran and which faults the tests detected.

For a focused run, use the file and method in the link. For example, run `python3 -B -m unittest discover -s tests -p test_phase_16.py -k test_drift -v`.

## Local roots

| Decision | Regression checks |
|---|---|
| [Locate a project on a different account](decisions/01-roots.md) | [`test_alias`](../tests/test_config.py#L40)<br>[`test_escape`](../tests/test_config.py#L34)<br>[`test_missing`](../tests/test_config.py#L29)<br>[`test_private_config`](../tests/test_config.py#L46) |
| [Reject malformed project maps before resolving directories](decisions/01-roots.md#0102--reject-malformed-project-maps-before-resolving-directories) | [`test_maps`](../tests/test_phase_01.py#L5) |
| [Keep workspace roots outside the incoming exchange](decisions/01-roots.md#0103--keep-workspace-roots-outside-the-incoming-exchange) | [`test_exchange`](../tests/test_phase_01.py#L13) |
| [Refuse a project that contains its own exchange](decisions/01-roots.md#0104--refuse-a-project-that-contains-its-own-exchange) | [`test_nested`](../tests/test_phase_01.py#L19) |
| [Distinguish a missing directory from an occupied path](decisions/01-roots.md#0105--distinguish-a-missing-directory-from-an-occupied-path) | [`test_file_collision`](../tests/test_phase_01.py#L28) |
| [Reject repeated project roots at the sender](decisions/01-roots.md#0106--reject-repeated-project-roots-at-the-sender) | [`test_duplicate`](../tests/test_phase_01.py#L37) |
| [Explain which part of a local mapping is missing](decisions/01-roots.md#0107--explain-which-part-of-a-local-mapping-is-missing) | [`test_diagnosis`](../tests/test_phase_01.py#L44) |

## Selected context

| Decision | Regression checks |
|---|---|
| [Choose the smallest useful context](decisions/02-context.md) | [`test_blocks`](../tests/test_context.py#L28)<br>[`test_channels`](../tests/test_context.py#L9)<br>[`test_explicit`](../tests/test_context.py#L56)<br>[`test_limit`](../tests/test_context.py#L69)<br>[`test_private`](../tests/test_context.py#L46)<br>[`test_torn`](../tests/test_context.py#L65) |
| [Exclude delegated turns from selected conversations](decisions/02-context.md#0202--exclude-delegated-turns-from-selected-conversations) | [`test_sidechain`](../tests/test_phase_02.py#L5) |
| [Stop on conflicting versions of one message](decisions/02-context.md#0203--stop-on-conflicting-versions-of-one-message) | [`test_conflict`](../tests/test_phase_02.py#L20) |
| [Screen compatibility characters and hidden formatting](decisions/02-context.md#0204--screen-compatibility-characters-and-hidden-formatting) | [`test_unicode`](../tests/test_phase_02.py#L28) |
| [Withhold pasted headers and terminal escape sequences](decisions/02-context.md#0205--withhold-pasted-headers-and-terminal-escape-sequences) | [`test_control`](../tests/test_phase_02.py#L35) |
| [Cap combined input bytes before selecting messages](decisions/02-context.md#0206--cap-combined-input-bytes-before-selecting-messages) | [`test_budget`](../tests/test_phase_02.py#L42) |
| [Count withheld and unassigned notes before opening a preview](decisions/02-context.md#0207--count-withheld-and-unassigned-notes-before-opening-a-preview) | [`test_summary`](../tests/test_phase_02.py#L52) |

## Writer durability

| Decision | Regression checks |
|---|---|
| [Approve one complete snapshot](decisions/03-write.md) | [`test_change`](../tests/test_store.py#L29)<br>[`test_denied`](../tests/test_store.py#L22)<br>[`test_edited_handoff`](../tests/test_store.py#L53)<br>[`test_link`](../tests/test_store.py#L67)<br>[`test_parallel`](../tests/test_store.py#L47)<br>[`test_replace`](../tests/test_store.py#L36) |
| [Reject redirected and multiply linked lock files](decisions/03-write.md#0302--reject-redirected-and-multiply-linked-lock-files) | [`test_linked_lock`](../tests/test_phase_03.py#L5) |
| [Keep replacement from splitting linked copies of local state](decisions/03-write.md#0303--keep-replacement-from-splitting-linked-copies-of-local-state) | [`test_split_link`](../tests/test_phase_03.py#L15) |
| [Stop before a truncated temporary write reaches the exchange](decisions/03-write.md#0304--stop-before-a-truncated-temporary-write-reaches-the-exchange) | [`test_short_write`](../tests/test_phase_03.py#L26) |
| [Distinguish a denied write from a failed storage flush](decisions/03-write.md#0305--distinguish-a-denied-write-from-a-failed-storage-flush) | [`test_durability`](../tests/test_phase_03.py#L44) |
| [Read back published bytes before returning a receipt](decisions/03-write.md#0306--read-back-published-bytes-before-returning-a-receipt) | [`test_lost_ack`](../tests/test_phase_03.py#L65) |
| [Recover a lost local receipt without publishing again](decisions/03-write.md#0307--recover-a-lost-local-receipt-without-publishing-again) | [`test_recover`](../tests/test_phase_03.py#L78) |

## Receiver validation

| Decision | Regression checks |
|---|---|
| [Distinguish availability from freshness](decisions/04-read.md) | [`test_clock`](../tests/test_receive.py#L31)<br>[`test_corruption`](../tests/test_receive.py#L45)<br>[`test_other_base`](../tests/test_receive.py#L38)<br>[`test_partial_mapping`](../tests/test_receive.py#L65)<br>[`test_untrusted`](../tests/test_receive.py#L52) |
| [Reject extra fields outside the approved snapshot](decisions/04-read.md#0402--reject-extra-fields-outside-the-approved-snapshot) | [`test_schema`](../tests/test_phase_04.py#L5) |
| [Reject dangling peer links before reporting missing data](decisions/04-read.md#0403--reject-dangling-peer-links-before-reporting-missing-data) | [`test_dangling`](../tests/test_phase_04.py#L20) |
| [Validate sender root uniqueness again on receipt](decisions/04-read.md#0404--validate-sender-root-uniqueness-again-on-receipt) | [`test_remote_duplicates`](../tests/test_phase_04.py#L31) |
| [Screen incoming text even when the sender skips filtering](decisions/04-read.md#0405--screen-incoming-text-even-when-the-sender-skips-filtering) | [`test_remote_filter`](../tests/test_phase_04.py#L40) |
| [Compare delivery with an independent writer receipt](decisions/04-read.md#0406--compare-delivery-with-an-independent-writer-receipt) | [`test_verify`](../tests/test_phase_04.py#L51) |

## Local references

| Decision | Regression checks |
|---|---|
| [Keep the receiving application independent](decisions/05-register.md) | [`test_consent`](../tests/test_bookmarks.py#L22)<br>[`test_retry`](../tests/test_bookmarks.py#L8) |
| [Refuse bookmark files readable by other accounts](decisions/05-register.md#0502--refuse-bookmark-files-readable-by-other-accounts) | [`test_private`](../tests/test_phase_05.py#L5) |
| [Protect registrations from malformed local bookmarks](decisions/05-register.md#0503--protect-registrations-from-malformed-local-bookmarks) | [`test_malformed`](../tests/test_phase_05.py#L17) |
| [List bookmark counts without printing private paths](decisions/05-register.md#0504--list-bookmark-counts-without-printing-private-paths) | [`test_saved`](../tests/test_phase_05.py#L31) |
| [Remove one reviewed bookmark without deleting project files](decisions/05-register.md#0505--remove-one-reviewed-bookmark-without-deleting-project-files) | [`test_forget`](../tests/test_phase_05.py#L40) |
| [Preview changed project locations before registration](decisions/05-register.md#0506--preview-changed-project-locations-before-registration) | [`test_compare`](../tests/test_phase_05.py#L53) |

## Workload admission

| Decision | Regression checks |
|---|---|
| [Tie exclusion to the foreground process](decisions/06-lock.md) | [`test_exec`](../tests/test_guard.py#L32)<br>[`test_probes`](../tests/test_guard.py#L12) |
| [Defer when the selected simulator has shut down](decisions/06-lock.md#0602--defer-when-the-selected-simulator-has-shut-down) | [`test_stale_device`](../tests/test_phase_06.py#L5) |
| [Hold work while devices are changing state](decisions/06-lock.md#0603--hold-work-while-devices-are-changing-state) | [`test_transition`](../tests/test_phase_06.py#L15) |
| [Explain failed Mac admission checks without device identifiers](decisions/06-lock.md#0604--explain-failed-mac-admission-checks-without-device-identifiers) | [`test_report`](../tests/test_phase_06.py#L22) |
| [Check foreground contention from another process](decisions/06-lock.md#0605--check-foreground-contention-from-another-process) | [`test_contender`](../tests/test_phase_06.py#L34) |
| [Prevent nested launches after a child closes inherited files](decisions/06-lock.md#0606--prevent-nested-launches-after-a-child-closes-inherited-files) | [`test_nested`](../tests/test_phase_06.py#L41) |

## Two-home rehearsal

| Decision | Regression checks |
|---|---|
| [Separate local replay from transport evidence](decisions/07-proof.md) | [`test_handoff`](../tests/test_demo.py#L9) |
| [Protect existing work from an accidental demo run](decisions/07-proof.md#0702--protect-existing-work-from-an-accidental-demo-run) | [`test_nonempty`](../tests/test_phase_07.py#L5) |
| [Audit the demo exchange and the receiving account together](decisions/07-proof.md#0703--audit-the-demo-exchange-and-the-receiving-account-together) | [`test_leak`](../tests/test_phase_07.py#L13) |
| [Reopen the registered workspace in a fresh reader process](decisions/07-proof.md#0704--reopen-the-registered-workspace-in-a-fresh-reader-process) | [`test_restart`](../tests/test_phase_07.py#L21) |
| [Fail the rehearsal on an unexpected response sequence](decisions/07-proof.md#0705--fail-the-rehearsal-on-an-unexpected-response-sequence) | [`test_false_success`](../tests/test_phase_07.py#L31) |

## Private setup

| Decision | Regression checks |
|---|---|
| [Create a private workspace configuration with sharing off](decisions/08-setup.md) | [`test_incomplete_pair`](../tests/test_setup.py#L33)<br>[`test_no_clobber`](../tests/test_setup.py#L25)<br>[`test_sender`](../tests/test_setup.py#L9) |
| [Validate the initial project before creating a configuration](decisions/08-setup.md#0802--validate-the-initial-project-before-creating-a-configuration) | [`test_linked_setup`](../tests/test_phase_08.py#L5) |
| [Set a receiving lifetime during initialization](decisions/08-setup.md#0803--set-a-receiving-lifetime-during-initialization) | [`test_ttl`](../tests/test_phase_08.py#L14) |
| [Review configuration identity without exposing file locations](decisions/08-setup.md#0804--review-configuration-identity-without-exposing-file-locations) | [`test_settings`](../tests/test_phase_08.py#L25) |
| [Change the sharing switch against a reviewed config revision](decisions/08-setup.md#0805--change-the-sharing-switch-against-a-reviewed-config-revision) | [`test_switch`](../tests/test_phase_08.py#L35) |
| [Attach new project folders without carrying over consent](decisions/08-setup.md#0806--attach-new-project-folders-without-carrying-over-consent) | [`test_attach`](../tests/test_phase_08.py#L44) |

## Input selection

| Decision | Regression checks |
|---|---|
| [Reject ambiguous selections and empty conversation exports](decisions/09-selection.md) | [`test_ambiguous`](../tests/test_selection.py#L10)<br>[`test_duplicate_selection`](../tests/test_selection.py#L17)<br>[`test_empty_export`](../tests/test_selection.py#L24) |
| [Apply strict decoding to receipts and local state](decisions/09-selection.md#0902--apply-strict-decoding-to-receipts-and-local-state) | [`test_strict`](../tests/test_phase_09.py#L5) |
| [Keep local config and private state out of handoffs](decisions/09-selection.md#0903--keep-local-config-and-private-state-out-of-handoffs) | [`test_self`](../tests/test_phase_09.py#L15) |
| [Stop structured exports from bypassing message filtering](decisions/09-selection.md#0904--stop-structured-exports-from-bypassing-message-filtering) | [`test_format`](../tests/test_phase_09.py#L30) |
| [Validate a new note before changing the local selection](decisions/09-selection.md#0905--validate-a-new-note-before-changing-the-local-selection) | [`test_select`](../tests/test_phase_09.py#L41) |
| [Clear selected notes without touching originals or shared files](decisions/09-selection.md#0906--clear-selected-notes-without-touching-originals-or-shared-files) | [`test_clear`](../tests/test_phase_09.py#L51) |

## Conditional updates

| Decision | Regression checks |
|---|---|
| [Require the prior receipt before replacing a peer snapshot](decisions/10-replacement.md) | [`test_compare_before_replace`](../tests/test_collision.py#L19)<br>[`test_foreign_content`](../tests/test_collision.py#L8) |
| [Preserve unfamiliar versions during replacement](decisions/10-replacement.md#1002--preserve-unfamiliar-versions-during-replacement) | [`test_prior_schema`](../tests/test_phase_10.py#L5) |
| [Detect a changed snapshot during receipt recovery](decisions/10-replacement.md#1003--detect-a-changed-snapshot-during-receipt-recovery) | [`test_receipt_race`](../tests/test_phase_10.py#L14) |
| [Compare outgoing content without renewing its timestamp](decisions/10-replacement.md#1004--compare-outgoing-content-without-renewing-its-timestamp) | [`test_diff`](../tests/test_phase_10.py#L28) |
| [Skip identical retries without extending freshness](decisions/10-replacement.md#1005--skip-identical-retries-without-extending-freshness) | [`test_changed_only`](../tests/test_phase_10.py#L42) |
| [Stop a replacement when the writer clock moves backwards](decisions/10-replacement.md#1006--stop-a-replacement-when-the-writer-clock-moves-backwards) | [`test_clock`](../tests/test_phase_10.py#L56) |

## Diagnostics

| Decision | Regression checks |
|---|---|
| [Report delivery problems without printing project text](decisions/11-status.md) | [`test_mixed`](../tests/test_status.py#L11)<br>[`test_permission`](../tests/test_status.py#L20) |
| [Summarize multiple peers without including their aliases](decisions/11-status.md#1102--summarize-multiple-peers-without-including-their-aliases) | [`test_rollup`](../tests/test_phase_11.py#L5) |
| [Prepare a reproducible text report for a mixed delivery failure](decisions/11-status.md#1103--prepare-a-reproducible-text-report-for-a-mixed-delivery-failure) | [`test_transcript`](../tests/test_phase_11.py#L14) |
| [Expose a read-only readiness result to local scripts](decisions/11-status.md#1104--expose-a-read-only-readiness-result-to-local-scripts) | [`test_exit_code`](../tests/test_phase_11.py#L29) |
| [Report clock skew separately from overdue handoffs](decisions/11-status.md#1105--report-clock-skew-separately-from-overdue-handoffs) | [`test_seconds`](../tests/test_phase_11.py#L54) |

## Scoped retrieval

| Decision | Regression checks |
|---|---|
| [Find project and unassigned notes in a current handoff](decisions/12-search.md) | [`test_empty`](../tests/test_find.py#L34)<br>[`test_scope`](../tests/test_find.py#L10) |
| [Match equivalent accented spellings across accounts](decisions/12-search.md#1202--match-equivalent-accented-spellings-across-accounts) | [`test_accent`](../tests/test_phase_12.py#L5) |
| [Separate a user request from a matching assistant reply](decisions/12-search.md#1203--separate-a-user-request-from-a-matching-assistant-reply) | [`test_role`](../tests/test_phase_12.py#L14) |
| [Return search positions without printing matching text](decisions/12-search.md#1204--return-search-positions-without-printing-matching-text) | [`test_positions`](../tests/test_phase_12.py#L28) |
| [Pin a numbered conversation result to the searched snapshot](decisions/12-search.md#1205--pin-a-numbered-conversation-result-to-the-searched-snapshot) | [`test_turn`](../tests/test_phase_12.py#L37) |
| [Keep sensitive search terms out of process arguments](decisions/12-search.md#1206--keep-sensitive-search-terms-out-of-process-arguments) | [`test_stdin`](../tests/test_phase_12.py#L53) |

## Disconnected recovery

| Decision | Regression checks |
|---|---|
| [Read saved bookmarks while the exchange is offline](decisions/13-offline.md) | [`test_disconnected`](../tests/test_offline.py#L11) |
| [Inspect saved directories without contacting the provider](decisions/13-offline.md#1302--inspect-saved-directories-without-contacting-the-provider) | [`test_local_status`](../tests/test_phase_13.py#L5) |
| [Resolve one offline project without listing the account](decisions/13-offline.md#1303--resolve-one-offline-project-without-listing-the-account) | [`test_one_root`](../tests/test_phase_13.py#L17) |
| [Checkpoint the reviewed bookmark list before recovery](decisions/13-offline.md#1304--checkpoint-the-reviewed-bookmark-list-before-recovery) | [`test_backup`](../tests/test_phase_13.py#L31) |
| [Restore an intact checkpoint only over reviewed local state](decisions/13-offline.md#1305--restore-an-intact-checkpoint-only-over-reviewed-local-state) | [`test_restore`](../tests/test_phase_13.py#L41) |
| [Discard one private checkpoint after a verified recovery](decisions/13-offline.md#1306--discard-one-private-checkpoint-after-a-verified-recovery) | [`test_retention`](../tests/test_phase_13.py#L61) |

## Directory identity

| Decision | Regression checks |
|---|---|
| [Detect duplicate bookmark directories by filesystem identity](decisions/14-aliases.md) | [`test_duplicate_identity`](../tests/test_aliases.py#L8) |
| [Recheck a selected directory immediately before identity lookup](decisions/14-aliases.md#1402--recheck-a-selected-directory-immediately-before-identity-lookup) | [`test_late_link`](../tests/test_phase_14.py#L5) |
| [Require review when a saved directory becomes a regular file](decisions/14-aliases.md#1403--require-review-when-a-saved-directory-becomes-a-regular-file) | [`test_occupied`](../tests/test_phase_14.py#L13) |
| [Report nested workspaces separately from duplicate folders](decisions/14-aliases.md#1404--report-nested-workspaces-separately-from-duplicate-folders) | [`test_nesting`](../tests/test_phase_14.py#L20) |
| [Apply current identity rules to older checkpoints](decisions/14-aliases.md#1405--apply-current-identity-rules-to-older-checkpoints) | [`test_restore_alias`](../tests/test_phase_14.py#L34) |
| [Stop registration when an older bookmark is redirected](decisions/14-aliases.md#1406--stop-registration-when-an-older-bookmark-is-redirected) | [`test_old_link`](../tests/test_phase_14.py#L47) |

## Transport simulation

| Decision | Regression checks |
|---|---|
| [Rehearse a delayed update and a reply across separate folders](decisions/15-delivery.md) | [`test_delayed_reply`](../tests/test_delivery.py#L9) |
| [Model an interrupted transfer without exposing partial bytes](decisions/15-delivery.md#1502--model-an-interrupted-transfer-without-exposing-partial-bytes) | [`test_interrupted`](../tests/test_phase_15.py#L5) |
| [Simulate a damaged note and a clean retransmission](decisions/15-delivery.md#1503--simulate-a-damaged-note-and-a-clean-retransmission) | [`test_corruption`](../tests/test_phase_15.py#L15) |
| [Replay expiry boundaries without changing the computer clock](decisions/15-delivery.md#1504--replay-expiry-boundaries-without-changing-the-computer-clock) | [`test_clock_matrix`](../tests/test_phase_15.py#L24) |
| [Exercise two processes competing for the writer lock](decisions/15-delivery.md#1505--exercise-two-processes-competing-for-the-writer-lock) | [`test_writer_race`](../tests/test_phase_15.py#L39) |
| [Verify independent writer locks across synthetic homes](decisions/15-delivery.md#1506--verify-independent-writer-locks-across-synthetic-homes) | [`test_accounts`](../tests/test_phase_15.py#L48) |
| [Detect an older snapshot arriving after the expected one](decisions/15-delivery.md#1507--detect-an-older-snapshot-arriving-after-the-expected-one) | [`test_rollback`](../tests/test_phase_15.py#L66) |

## Catalog registration

| Decision | Regression checks |
|---|---|
| [Register ready projects from one reviewed catalog](decisions/16-batch.md) | [`test_changed_receipt`](../tests/test_batch.py#L36)<br>[`test_conflicting_batch`](../tests/test_batch.py#L30)<br>[`test_hydration`](../tests/test_batch.py#L21) |
| [Preview catalog additions without writing bookmarks](decisions/16-batch.md#1602--preview-catalog-additions-without-writing-bookmarks) | [`test_dry_run`](../tests/test_phase_16.py#L5) |
| [Restrict a batch to explicitly named projects](decisions/16-batch.md#1603--restrict-a-batch-to-explicitly-named-projects) | [`test_subset`](../tests/test_phase_16.py#L19) |
| [Revalidate the peer receipt before committing a batch](decisions/16-batch.md#1604--revalidate-the-peer-receipt-before-committing-a-batch) | [`test_midflight`](../tests/test_phase_16.py#L38) |
| [Preserve out-of-band bookmark edits during registration](decisions/16-batch.md#1605--preserve-out-of-band-bookmark-edits-during-registration) | [`test_drift`](../tests/test_phase_16.py#L59) |
| [Acknowledge registrations only after reading them back](decisions/16-batch.md#1606--acknowledge-registrations-only-after-reading-them-back) | [`test_readback`](../tests/test_phase_16.py#L78) |

## CLI acceptance

| Decision | Regression checks |
|---|---|
| [Check catalog retries through the command line](decisions/17-acceptance.md) | [`test_cli_retry`](../tests/test_batch_cli.py#L11) |
| [Report registration separately from successful delivery](decisions/17-acceptance.md#1702--report-registration-separately-from-successful-delivery) | [`test_receipt`](../tests/test_phase_17.py#L5) |
| [Bound catalog acceptance to two snapshot reads](decisions/17-acceptance.md#1703--bound-catalog-acceptance-to-two-snapshot-reads) | [`test_bounded`](../tests/test_phase_17.py#L17) |
| [Check for missing and unexpected projects before adoption](decisions/17-acceptance.md#1704--check-for-missing-and-unexpected-projects-before-adoption) | [`test_expected`](../tests/test_phase_17.py#L38) |
| [Gate project work on a nonempty registered catalog](decisions/17-acceptance.md#1705--gate-project-work-on-a-nonempty-registered-catalog) | [`test_complete`](../tests/test_phase_17.py#L45) |
| [Suggest the next recovery check without performing it](decisions/17-acceptance.md#1706--suggest-the-next-recovery-check-without-performing-it) | [`test_remedy`](../tests/test_phase_17.py#L79) |
| [Rehearse first use through delayed pickup and offline restore](decisions/17-acceptance.md#1707--rehearse-first-use-through-delayed-pickup-and-offline-restore) | [`test_walkthrough`](../tests/test_phase_17.py#L101) |
