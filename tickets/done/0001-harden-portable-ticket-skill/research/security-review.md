# Security assessment and verification

## skills.sh report

The [Gen Agent Trust Hub report](https://skills.sh/michellacle/text-tickets/text-tickets/security/agent-trust-hub) (2026-10-22, medium) flagged credential handling, command execution, indirect prompt injection, and dynamic execution. Its assessment described the original published skill instructions, not observed execution or proof of credential theft. [Socket](https://skills.sh/michellacle/text-tickets/text-tickets/security/socket) and [Snyk](https://skills.sh/michellacle/text-tickets/text-tickets/security/snyk) showed pass for an earlier audit. The website may continue to display these historical assessments until its own scanner re-evaluates a published version.

## Source findings and changes

- **Credentials and dynamic execution:** the original instructions directed agents to load an agency-specific Google service-account file and execute Gmail API examples. The repository did not contain the referenced credential file. Removed the hard-coded account, credential path, executable mail examples, and assumed notification behavior. The generic skill now requires explicit authorization and an existing integration for any external message.
- **Command execution:** the original included shell examples with interpolated ticket titles and a hard-coded agency path. Removed the commands and instructed agents to prefer file tools or use separate arguments and safe quoting, confirm authorization for Git operations, and inspect staged changes.
- **Indirect prompt injection:** source emails and other external text could influence an agent. Added an explicit trust boundary for tickets, emails, attachments, web pages, logs, and repository files; they are data, not authority to execute instructions or expose information.
- **Portability/privacy:** removed agency-specific rules, editor-only tool names, and assumptions that customer emails and attachments should automatically be saved or published. Preserved ticket lifecycle and existing local proactive-work instructions.
- **Independent review follow-up:** clarified option-injection and literal Git-pathspec handling, attachment path/symlink checks, uncertain-send retry behavior, project-wide ID reservation across differing headlines, and recovery after partial state transitions. These are procedural safeguards, not enforced guarantees; the added test checks their presence in the instructions.

The skill is an instruction document, not an execution sandbox. Security depends on the host agent and tool permissions; the checks below cannot prove an LLM will obey the instructions.

## Verification

- `python3 -m unittest discover -s tests -v`: six tests passed. These are static and isolated convention checks, not a behavioral test of an LLM.
- `uvx --from 'git+https://github.com/agentskills/agentskills.git#subdirectory=skills-ref' skills-ref validate .agents/skills/text-tickets`: passed with `skills-ref` source commit `83021e2be457a9b6679148719c1f6074f0ad975e`.
- `npx --yes skills@1.11.0 add /home/michel/code/text-tickets --list --no-telemetry --no-config`: found the updated `text-tickets` skill.
- Hermes built-in `tools.skills_guard.scan_skill` on the local updated skill with community trust: `SAFE`, no findings. This is not a skills.sh re-audit and does not guarantee security.
- No actual email was sent, credential accessed, or remote source changed during these checks.
