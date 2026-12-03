import asyncio
import os
from playwright.async_api import async_playwright

async def main():
    out_dir = os.path.join(os.path.dirname(__file__), "reports", "figures")
    os.makedirs(out_dir, exist_ok=True)
    
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        # Large enough viewport for good dashboard screenshots
        context = await browser.new_context(viewport={"width": 1920, "height": 1080})
        page = await context.new_page()
        
        url = "http://localhost:3000/"
        print(f"Navigating to {url}")
        
        # Load the main page
        await page.goto(url)
        # Wait for data to load (e.g. wait for text 'Showing' or similar, or just wait a bit)
        await asyncio.sleep(3)
        
        print("Capturing Executive Overview...")
        await page.screenshot(path=os.path.join(out_dir, "dashboard_executive_overview.png"), full_page=True)
        
        tabs = [
            ("Student Explorer", "dashboard_student_explorer.png"),
            ("Intervention Center", "dashboard_intervention_center.png"),
            ("Resource Optimizer", "dashboard_resource_optimizer.png"),
            ("Schools & District", "dashboard_schools_view.png"),
            ("Model Benchmark & XAI", "dashboard_model_benchmark.png"),
            ("Fairness & Data Quality", "dashboard_fairness_audit.png")
        ]
        
        for tab_name, filename in tabs:
            print(f"Switching to {tab_name}...")
            await page.click(f"text={tab_name}")
            await asyncio.sleep(2)  # wait for data/animations to load
            print(f"Capturing {filename}...")
            await page.screenshot(path=os.path.join(out_dir, filename), full_page=True)
            
        # For the modal, first go to Student Explorer, then click on the first student's Profile 360 button
        print("Switching to Student Explorer for Profile 360 Modal...")
        await page.click("text=Student Explorer")
        await asyncio.sleep(2)
        print("Opening modal...")
        await page.click("text=Profile 360")
        await asyncio.sleep(2)
        print("Capturing dashboard_student_profile_modal.png...")
        await page.screenshot(path=os.path.join(out_dir, "dashboard_student_profile_modal.png"), full_page=True)
        
        await browser.close()
        print("Screenshots captured successfully.")

if __name__ == "__main__":
    asyncio.run(main())
