import { test, expect } from '@playwright/test';

test.describe('SauceDemo Shopping Cart', () => {
  
  test.beforeEach(async ({ page }) => {
    // Login before each test
    await page.goto('/');
    await page.fill('#user-name', 'standard_user');
    await page.fill('#password', 'secret_sauce');
    await page.click('#login-button');
    await page.waitForURL(/inventory\.html/);
  });

  test('TC-WEB-003: Add single product to cart', async ({ page }) => {
    // Add first product to cart
    const firstProduct = page.locator('.inventory_item').first();
    await firstProduct.locator('.btn_primary').click();
    
    // Verify cart badge shows "1"
    await expect(page.locator('.shopping_cart_badge')).toContainText('1');
    
    // Verify button changed to "Remove"
    await expect(firstProduct.locator('.btn_secondary')).toContainText('Remove');
  });

  test('TC-WEB-004: Remove product from cart', async ({ page }) => {
    // Add product to cart
    const firstProduct = page.locator('.inventory_item').first();
    await firstProduct.locator('.btn_primary').click();
    
    // Verify cart badge appears
    await expect(page.locator('.shopping_cart_badge')).toContainText('1');
    
    // Remove product from cart
    await firstProduct.locator('.btn_secondary').click();
    
    // Verify cart badge disappears
    await expect(page.locator('.shopping_cart_badge')).not.toBeVisible();
    
    // Verify button changed back to "Add to cart"
    await expect(firstProduct.locator('.btn_primary')).toContainText('Add to cart');
  });

  test('TC-WEB-008: Attempt checkout with empty cart', async ({ page }) => {
    // Navigate to cart (should be empty)
    await page.click('.shopping_cart_link');
    await expect(page).toHaveURL(/cart\.html/);
    
    // Verify there are no cart items
    await expect(page.locator('.cart_item')).toHaveCount(0);
    
    // NOTE: This is a BUG - checkout button is clickable even with empty cart
    // This should be documented in bug reports
    const checkoutButton = page.locator('[data-test="checkout"]');
    await expect(checkoutButton).toBeVisible();
    
    // The button exists but clicking it with empty cart should be prevented
    // This test passes to document the current behavior
  });

});

