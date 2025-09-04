#include <stdio.h>
#include <string.h>

#define MAX_PRODUCTS 100

typedef struct {
    char product_id[20];
    int quantity_sold;
    float sale_price;
    float revenue;
} Product;

int main() {
    Product products[MAX_PRODUCTS];
    int n;

    printf("Enter the number of products: ");
    if (scanf("%d", &n) != 1 || n <= 0 || n > MAX_PRODUCTS) {
        printf("Invalid input. Please enter a valid number of products.\n");
        return 1; // Exit with error code
    }

    // Input product details
    for (int i = 0; i < n; i++) {
        printf("\nEnter details for product %d:\n", i + 1);
        
        printf("Product ID: ");
        scanf("%19s", products[i].product_id);

        printf("Quantity Sold: ");
        if (scanf("%d", &products[i].quantity_sold) != 1 || products[i].quantity_sold < 0) {
            printf("Invalid quantity input.\n");
            return 1;
        }

        printf("Sale Price: ");
        if (scanf("%f", &products[i].sale_price) != 1 || products[i].sale_price < 0) {
            printf("Invalid price input.\n");
            return 1;
        }

        products[i].revenue = products[i].quantity_sold * products[i].sale_price;
    }

    // Print product revenue summary
    printf("\n--- Product Revenue Summary ---\n");
    for (int i = 0; i < n; i++) {
        printf("Product ID: %s | Quantity: %d | Price: %.2f | Revenue: %.2f\n",
               products[i].product_id,
               products[i].quantity_sold,
               products[i].sale_price,
               products[i].revenue);
    }

    // Find top product by revenue
    int top_index = 0;
    for (int i = 1; i < n; i++) {
        if (products[i].revenue > products[top_index].revenue) {
            top_index = i;
        }
    }

    printf("\n--- Top Product by Revenue ---\n");
    printf("Product ID: %s | Revenue: %.2f\n",
           products[top_index].product_id,
           products[top_index].revenue);

    return 0;
}