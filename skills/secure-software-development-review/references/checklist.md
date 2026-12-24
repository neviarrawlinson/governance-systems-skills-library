# Secure Software Development Checklist

## Urgent
- [ ] An exposed secret is replaced, and not only deleted.
- [ ] A weakness that is also in the live version has its own action.
- [ ] No secret and no attack steps were copied into the output.

## Release
- [ ] Each serious finding was checked: does it ship, can it be reached, who confirmed it?
- [ ] A finding that does not ship was not used as a blocker.
- [ ] The checks ran on this version.
- [ ] What lifts each block is stated. A deadline was not treated as a reason.
- [ ] Any risk acceptance comes from someone with authority outside the delivery team.

## Practice
- [ ] Review coverage counts bots, administrators, and AI tools, and the groups add up to the total.
- [ ] People who can bypass a rule are named by role.
- [ ] A check that only warns is reported as not stopping a release.
- [ ] The list of parts was compared with the version that ships.
- [ ] Real customer data in testing was looked for.
- [ ] Build access and the place of signing were checked.

## Result
- [ ] Each part of the claim has its own result.
- [ ] Rules are listed as questions for counsel, with their current status.
- [ ] Each action has an owner and a date.
