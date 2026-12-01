# Build GameStore.Api (Domain Layer + Data Access Layer) เป็น Docker image
# ใช้ผ่าน docker-compose.yml ที่ root ของโปรเจกต์ (build context = root เพราะต้องใช้ 3 project)

# ---------- ขั้นที่ 1: build ด้วย .NET SDK ----------
FROM mcr.microsoft.com/dotnet/sdk:10.0 AS build
WORKDIR /src

# copy เฉพาะไฟล์ project ก่อน แล้ว restore NuGet (Docker จะ cache ขั้นนี้ไว้ ถ้า package ไม่เปลี่ยนก็ไม่ต้องโหลดใหม่)
COPY GameStore.Contracts/GameStore.Contracts.csproj GameStore.Contracts/
COPY GameStore.DataAccess/GameStore.DataAccess.csproj GameStore.DataAccess/
COPY GameStore.Api/GameStore.Api.csproj GameStore.Api/
RUN dotnet restore GameStore.Api/GameStore.Api.csproj

# copy source code ที่เหลือ แล้ว publish
COPY GameStore.Contracts/ GameStore.Contracts/
COPY GameStore.DataAccess/ GameStore.DataAccess/
COPY GameStore.Api/ GameStore.Api/
RUN dotnet publish GameStore.Api/GameStore.Api.csproj -c Release -o /app --no-restore

# ---------- ขั้นที่ 2: image สำหรับ run (เล็กกว่า ไม่มี SDK) ----------
FROM mcr.microsoft.com/dotnet/aspnet:10.0
WORKDIR /app
COPY --from=build /app .
ENV ASPNETCORE_HTTP_PORTS=8080
EXPOSE 8080
ENTRYPOINT ["dotnet", "GameStore.Api.dll"]
