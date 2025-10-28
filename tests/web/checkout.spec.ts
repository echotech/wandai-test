import { test, expect } from '@playwright/test';

test.describe('SauceDemo Checkout Flow', () => {
  
  test.beforeEach(async ({ page }) => {
    // Login
    await page.goto('/');
    await page.fill('#user-name', 'standard_user');
    await page.fill('#password', 'secret_sauce');
    await page.click('#login-button');
    await page.waitForURL(/inventory\.html/);
  });

  test('TC-WEB-007: Complete checkout flow E2E', async ({ page }) => {
    // Step 1: Add product to cart
    await page.locator('.inventory_item').first().locator('.btn_primary').click();
    
    // Step 2: Navigate to cart
    await page.click('.shopping_cart_link');
    await expect(page).toHaveURL(/cart\.html/);
    
    // Step 3: Verify cart contents
    await expect(page.locator('.cart_item')).toHaveCount(1);
    
    // Step 4: Proceed to checkout
    await page.click('[data-test="checkout"]');
    await expect(page).toHaveURL(/checkout-step-one\.html/);
    
    // Step 5: Fill in customer information
    await page.fill('[data-test="firstName"]', 'John');
    await page.fill('[data-test="lastName"]', 'Doe');
    await page.fill('[data-test="postalCode"]', '12345');
    
    // Step 6: Continue to payment
    await page.click('[data-test="continue"]');
    await expect(page).toHaveURL(/checkout-step-two\.html/);
    
    // Step 7: Verify order summary
    await expect(page.locator('.cart_item')).toHaveCount(1);
    await expect(page.locator('.summary_subtotal_label')).toBeVisible();
    
    // Step 8: Complete order
    await page.click('[data-test="finish"]');
    
    // Step 9: Verify success message
    await expect(page.locator('.complete-header')).toContainText('Thank you for your order!');
    await expect(page.locator('.complete-text')).toContainText('Your order has been dispatched');
  });

  test('TC-WEB-005: Sort products by price low to high', async ({ page }) => {
    // Verify sort dropdown is present (using class selector)
    const sortDropdown = page.locator('.product_sort_container');
    await expect(sortDropdown).toBeVisible();
    
    // Get initial prices
    const initialPrices = await page.locator('.inventory_item_price').allTextContents();
    
    // Apply sort by price: low to high
    await sortDropdown.selectOption('lohi');
    
    // Wait for sorting to complete
    await page.waitForTimeout(500);
    
    // Verify products are sorted by price
    const sortedPrices = await page.locator('.inventory_item_price').allTextContents();
    const numericPrices = sortedPrices.map(price => parseFloat(price.replace('$', '')));
    
    // Verify prices are in ascending order
    const expectedPrices = [...numericPrices].sort((a, b) => a - b);
    expect(numericPrices).toEqual(expectedPrices);
  });

  test('TC-WEB-006: Sort products by name Z to A', async ({ page }) => {
    // Get initial product names
    const initialProducts = await page.locator('.inventory_item_name').allTextContents();
    
    // Sort by name Z to A (using class selector)
    const sortDropdown = page.locator('.product_sort_container');
    await sortDropdown.selectOption('za');
    
    // Wait for sorting to complete
    await page.waitForTimeout(500);
    
    // Get sorted product names
    const sortedProducts = await page.locator('.inventory_item_name').allTextContents();
    
    // Verify products are sorted alphabetically Z to A
    const expectedOrder = [...sortedProducts].sort().reverse();
    expect(sortedProducts).toEqual(expectedOrder);
  });

});

