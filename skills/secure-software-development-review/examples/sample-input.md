# Sample Input: Secure Software Development Review

Can version 3.4 go out on Thursday? Today is November 10, 2026.

Organization: Quillstone Libraries Software  
Product: a room booking app for public libraries. Version 3.4 adds a calendar export.  
Merges since version 3.3: 58. All 58 were approved by a second person. The rule cannot be bypassed.  
Scans on version 3.4, November 9: code scan, no High or Critical. Open source scan: 1 High in a tool used only to run tests. It is not in the product. Secret scan: clean.  
A failed scan stops the build.  
Low finding: an error page shows the server version.  
Versions of open source parts are fixed. The build makes an SBOM. Version 3.4 was built and signed by the pipeline.  
Test data is made up.  
Design review of the export feature: October 14.
