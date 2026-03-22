# Quick CSS Link Reference for Each Page

Copy and paste the appropriate CSS links into each page's `<head>` section:

---

## PUBLIC PAGES (No Login Required)

### 1. Homepage.html
```html
<link rel="stylesheet" href="{% static 'css/bootstrap.min.css' %}">
<link rel="stylesheet" href="{% static 'css/base.css' %}">
<link rel="stylesheet" href="{% static 'css/homepage.css' %}">
```

### 2. Login.html
```html
<link rel="stylesheet" href="{% static 'css/bootstrap.min.css' %}">
<link rel="stylesheet" href="{% static 'css/base.css' %}">
<link rel="stylesheet" href="{% static 'css/login.css' %}">
```

### 3. Register.html
```html
<link rel="stylesheet" href="{% static 'css/bootstrap.min.css' %}">
<link rel="stylesheet" href="{% static 'css/base.css' %}">
<link rel="stylesheet" href="{% static 'css/register.css' %}">
```

### 4. Aboutus.html
```html
<link rel="stylesheet" href="{% static 'css/bootstrap.min.css' %}">
<link rel="stylesheet" href="{% static 'css/base.css' %}">
<link rel="stylesheet" href="{% static 'css/aboutus.css' %}">
```

### 5. Contact.html
```html
<link rel="stylesheet" href="{% static 'css/bootstrap.min.css' %}">
<link rel="stylesheet" href="{% static 'css/base.css' %}">
<link rel="stylesheet" href="{% static 'css/contact.css' %}">
```

### 6. All_faq.html
```html
<link rel="stylesheet" href="{% static 'css/bootstrap.min.css' %}">
<link rel="stylesheet" href="{% static 'css/base.css' %}">
<link rel="stylesheet" href="{% static 'css/faq-reviews.css' %}">
```

---

## DASHBOARD PAGES (With Sidebar Layout)

### 7. Allcategory.html
```html
<link rel="stylesheet" href="{% static 'css/bootstrap.min.css' %}">
<link rel="stylesheet" href="{% static 'css/base.css' %}">
<link rel="stylesheet" href="{% static 'css/dashboard.css' %}">
<link rel="stylesheet" href="{% static 'css/categories.css' %}">
```

### 8. Addcategory.html
```html
<link rel="stylesheet" href="{% static 'css/bootstrap.min.css' %}">
<link rel="stylesheet" href="{% static 'css/base.css' %}">
<link rel="stylesheet" href="{% static 'css/dashboard.css' %}">
<link rel="stylesheet" href="{% static 'css/categories.css' %}">
```

### 9. Editcategory.html
```html
<link rel="stylesheet" href="{% static 'css/bootstrap.min.css' %}">
<link rel="stylesheet" href="{% static 'css/base.css' %}">
<link rel="stylesheet" href="{% static 'css/dashboard.css' %}">
<link rel="stylesheet" href="{% static 'css/categories.css' %}">
```

---

## JOURNAL PAGES

### 10. Addjournal.html
```html
<link rel="stylesheet" href="{% static 'css/bootstrap.min.css' %}">
<link rel="stylesheet" href="{% static 'css/base.css' %}">
<link rel="stylesheet" href="{% static 'css/dashboard.css' %}">
<link rel="stylesheet" href="{% static 'css/journal.css' %}">
```

### 11. Editjournal.html
```html
<link rel="stylesheet" href="{% static 'css/bootstrap.min.css' %}">
<link rel="stylesheet" href="{% static 'css/base.css' %}">
<link rel="stylesheet" href="{% static 'css/dashboard.css' %}">
<link rel="stylesheet" href="{% static 'css/journal.css' %}">
```

### 12. Viewjournal.html
```html
<link rel="stylesheet" href="{% static 'css/bootstrap.min.css' %}">
<link rel="stylesheet" href="{% static 'css/base.css' %}">
<link rel="stylesheet" href="{% static 'css/journal.css' %}">
```

---

## PROFILE & ACCOUNT PAGES

### 13. Edit_profile.html
```html
<link rel="stylesheet" href="{% static 'css/bootstrap.min.css' %}">
<link rel="stylesheet" href="{% static 'css/base.css' %}">
<link rel="stylesheet" href="{% static 'css/dashboard.css' %}">
<link rel="stylesheet" href="{% static 'css/profile.css' %}">
```

### 14. User_profile.html
```html
<link rel="stylesheet" href="{% static 'css/bootstrap.min.css' %}">
<link rel="stylesheet" href="{% static 'css/base.css' %}">
<link rel="stylesheet" href="{% static 'css/dashboard.css' %}">
<link rel="stylesheet" href="{% static 'css/profile.css' %}">
```

### 15. Change_password.html
```html
<link rel="stylesheet" href="{% static 'css/bootstrap.min.css' %}">
<link rel="stylesheet" href="{% static 'css/base.css' %}">
<link rel="stylesheet" href="{% static 'css/profile.css' %}">
```

### 16. Forget_password.html
```html
<link rel="stylesheet" href="{% static 'css/bootstrap.min.css' %}">
<link rel="stylesheet" href="{% static 'css/base.css' %}">
<link rel="stylesheet" href="{% static 'css/profile.css' %}">
```

---

## REVIEWS PAGE

### 17. Myreviews.html
```html
<link rel="stylesheet" href="{% static 'css/bootstrap.min.css' %}">
<link rel="stylesheet" href="{% static 'css/base.css' %}">
<link rel="stylesheet" href="{% static 'css/dashboard.css' %}">
<link rel="stylesheet" href="{% static 'css/faq-reviews.css' %}">
```

---

## COMPONENTS (Do not link CSS to these - they are included in parent pages)

- `navbar.html` - Included in all pages
- `sidebar.html` - Included in dashboard pages
- `footer.html` - Included in all pages

---

## ⚠️ IMPORTANT NOTES

1. **Always start with:**
   ```html
   {% load static %}
   ```
   at the top of your template

2. **Remove all inline `<style>` tags** - Move content to page-specific CSS file

3. **Remove all CDN links** - Use offline Bootstrap:
   ```html
   <!-- ❌ DON'T USE: -->
   <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
   
   <!-- ✅ USE INSTEAD: -->
   <link rel="stylesheet" href="{% static 'css/bootstrap.min.css' %}">
   ```

4. **CSS Load Order (IMPORTANT):**
   1. Bootstrap.min.css (base framework)
   2. Base.css (global customizations)
   3. Page-specific CSS (page customizations)

5. **JavaScript should be at bottom** before closing `</body>`:
   ```html
   <script src="{% static 'js/bootstrap.bundle.min.js' %}"></script>
   ```

---

## File Locations

- CSS Files: `Statics/css/`
- Bootstrap CSS: `Statics/css/bootstrap.min.css`
- Bootstrap JS: `Statics/js/bootstrap.bundle.min.js`
- Google Fonts: Keep external (already CDN, no offline backup needed)

---

## Testing Checklist

- [ ] Page loads without errors
- [ ] All styles are applied correctly
- [ ] Colors match the theme
- [ ] Responsive design works (test on mobile)
- [ ] Bootstrap components work (buttons, modals, dropdowns, etc.)
- [ ] No console errors in browser DevTools
- [ ] Navigation links work
- [ ] Forms are styled correctly

---

**Ready to use!** Copy the links from above and paste them into each HTML template's `<head>` section.
