async function cari() {

    const url = document.getElementById("keyword").value;

    if(url==""){
        alert("Masukkan URL website");
        return;
    }

    const response = await fetch("/scrape",{

        method:"POST",

        headers:{
            "Content-Type":"application/json"
        },

        body:JSON.stringify({
            url:url
        })

    });

    const data = await response.json();

    const tbody=document.getElementById("hasil");

    tbody.innerHTML="";

    let row=`
    <tr>

        <td>${data.nama}</td>

        <td>${data.email.join("<br>")}</td>

        <td>${data.telepon.join("<br>")}</td>

        <td>${data.alamat}</td>

    </tr>
    `;

    tbody.innerHTML=row;

}