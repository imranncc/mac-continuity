# 08 · Create a private workspace configuration with sharing off

Proposed. First use needs a known base directory and an alias before a peer can resolve any project.

Editing a copied sender file risks retaining its selection. Create an exclusive local file with no inputs and require an explicit project and folder pair.

Existing directories make setup predictable. The operator still provisions the provider and chooses the correct local folder.

**Evidence to look for**

Load a new configuration, verify mode 0600 and an empty exchange, then try to replace an existing file. Its bytes must stay intact.

Check that configuration backups stay private.

[Earlier decision](07-proof.md)

## 08.02 · Validate the initial project before creating a configuration

An existing directory link may lead outside the selected parent.

Discovering that mistake after writing a config leaves a broken setup behind.

Reject an initial linked directory and verify no new file is created.

## 08.03 · Set a receiving lifetime during initialization

Fast-moving work may need a shorter window than the default day.

An invalid lifetime must not create an unusable config.

Reject zero before creation and persist the maximum permitted value in seconds.

## 08.04 · Review configuration identity without exposing file locations

A configuration can change while an operator reviews the destination.

Comparing the peer alias alone misses a changed lifetime or destination.

Change only the lifetime. The revision must change while the report excludes local paths.

## 08.05 · Change the sharing switch against a reviewed config revision

Operators need a way to turn off publishing without hand-editing JSON.

A stale edit can re-enable a newly redirected configuration.

Turn off sharing, reject the old revision and ensure neither operation created an exchange file.

## 08.06 · Attach new project folders without carrying over consent

A new project should not inherit the previous sharing selection.

Keeping publication enabled after changing project scope weakens operator control.

Add an existing directory, require sharing off, and reject an exact duplicate without a second write.
