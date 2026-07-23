fetch("http://127.0.0.1:5000/customer")
.then(response => response.json())
.then(data => {

    let table = document.getElementById("customerTable");

    data.forEach(customer => {

        table.innerHTML += `
        <tr>
            <td>${customer.cusid}</td>
            <td>${customer.cusname}</td>
            <td>${customer.email}</td>
            <td>${customer.phone}</td>
        </tr>
        `;

    });

})
.catch(error => console.log(error));