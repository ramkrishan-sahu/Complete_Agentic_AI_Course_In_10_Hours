UV:
uv init
uv venv

## Handles the error:
E:\DS_projects\Complete_Agentic_AI_Course_In_10_Hours\.venv\Scripts\activate.ps1 cannot be        
loaded because running scripts is disabled on this system. For more information, see 
about_Execution_Policies at https:/go.microsoft.com/fwlink/?LinkID=135170.
At line:1 char:2
+  .venv\Scripts\activate
+  ~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : SecurityError: (:) [], PSSecurityException
    + FullyQualifiedErrorId : UnauthorizedAccess


Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

.venv\Scripts\activate

Basic agent:
Response that we get from call Tool is context. We need to pass this context to the LLM to generate the next response

