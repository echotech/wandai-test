# Bug Report #004

**Title**: Checkout button remains accessible when shopping cart is empty

**Severity**: Medium  
**Priority**: Medium

**Environment**:
- OS: Windows 10
- Browser: Chrome (Chromium via Playwright)
- Version: Chrome 141, Playwright 1.40
- Application: SauceDemo (https://www.saucedemo.com/)
- User: standard_user

**Steps to Reproduce**:
1. Log in to SauceDemo with any valid credentials
2. Do not add any items to the shopping cart
3. Click on the shopping cart icon
4. Observe the cart page

**Expected**: 
- Checkout button should be disabled or hidden when cart is empty
- User should be prompted to add items before proceeding to checkout
- Clear indication that checkout requires items in cart

**Actual**: 
- Checkout button is visible and clickable even with empty cart
- Button allows user to proceed to checkout page despite having 0 items
- No client-side validation prevents empty cart checkout

**Evidence**: 
Screenshot showing empty cart with visible/clickable checkout button:
```
Cart contains: 0 items
Checkout button: Visible and enabled
Cart list shows: Only headers (QTYDescription) with no items
```

**Impact**: 
- **User Experience**: Confusing user flow - users can proceed to checkout with empty cart
- **Business Logic**: Bypasses business rules requiring at least one item
- **Data Integrity**: Could lead to orders with 0 items being processed
- **Security**: May allow edge cases in payment processing

**Suspected Cause**: 
Missing client-side validation to check if cart contains items before showing/enabling checkout button. The application only validates on the server side after form submission.

**Fix Hypothesis**: 
1. Add client-side validation to check cart item count
2. Disable checkout button when `cart_item` count is 0
3. Add visual feedback to user explaining minimum requirements
4. Consider showing informational message: "Add at least one item to proceed"

**Code Suggestion**:
```javascript
// In cart page component
const cartItemCount = document.querySelectorAll('.cart_item').length;
const checkoutButton = document.querySelector('[data-test="checkout"]');

if (cartItemCount === 0) {
  checkoutButton.style.display = 'none'; // Or disable
  showMessage('Please add items to your cart');
}
```

**Retest Plan**: 
1. Log in and navigate to empty cart
2. Verify checkout button is disabled/hidden
3. Add one item to cart
4. Verify checkout button becomes enabled
5. Remove all items
6. Verify checkout button is disabled again
7. Test edge cases with multiple add/remove cycles

**Additional Notes**: 
This demonstrates a defensive programming principle - validate on both client and server side. Client-side validation improves UX, while server-side validation ensures security.

**Related Test**: `TC-WEB-008: Attempt checkout with empty cart`

**Reported By**: QA Engineer  
**Date**: October 27, 2025

