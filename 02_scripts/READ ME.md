Specification Documents:

1. spec_master.md (Infrastructure)
2. spec_ui.md (Visuals/Nav)
3. spec_features.md (Page-specific features)
4. spec_deployment.md (Setup/Automation)
5. spec_backend.md (Routes/API Logic)
6. spec_files.md (Manifest/File List)

scripts:

1. bundle_specs: loops through specs directory and bundles into a single specification file ready to feed to LLM. The output file is master_context_mainifest.md
2. gemini_client: uses gemini api key from secrets directory and integrates with gemini api for LLM calls
3. build_repo: calls bundle_specs which generates master context manifest, contains master prompt for full repo generation, uses gemini client to call LLM to create/get full repo and code files, parses out code files, creates virtual environment, creates application folders and files




