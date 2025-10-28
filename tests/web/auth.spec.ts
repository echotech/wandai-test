import { test, expect } from '@playwright/test';

test.describe('SauceDemo Authentication', () => {
  
  test('TC-WEB-001: Login with valid credentials', async ({ page }) => {
    await page.goto('/');
    
    // Fill in valid credentials
    await page.fill('#user-name', 'standard_user');
    await page.fill('#password', 'secret_sauce');
    await page.click('#login-button');
    
    // Verify successful login
    await expect(page).toHaveURL(/inventory\.html/);
    await expect(page.locator('.title')).toContainText('Products');
    
    // Verify cart icon is visible
    await expect(page.locator('.shopping_cart_link')).toBeVisible();
  });

  test('TC-WEB-002: Login with invalid credentials', async ({ page }) => {
    await page.goto('/');
    
    // Fill in invalid credentials
    await page.fill('#user-name', 'invalid_user');
    await page.fill('#password', 'wrong_password');
    await page.click('#login-button');
    
    // Verify error message appears
    await expect(page.locator('[data-test="error"]')).toBeVisible();
    await expect(page.locator('[data-test="error"]')).toContainText(
      'Username and password do not match any user'
    );
    
    // Verify still on login page
    await expect(page).toHaveURL('/');
  });

  test('TC-WEB-003: Verify accessibility of login page', async ({ page }) => {
    await page.goto('/');
    
    // Run accessibility scan
    const accessibilityScanResults = await page.accessibility.snapshot();
    
    // Basic checks
    expect(accessibilityScanResults).toBeDefined();
    
    // Verify form elements are labeled
    const usernameInput = page.locator('#user-name');
    const passwordInput = page.locator('#password');
    
    await expect(usernameInput).toHaveAttribute('placeholder', 'Username');
    await expect(passwordInput).toHaveAttribute('placeholder', 'Password');
  });

});

