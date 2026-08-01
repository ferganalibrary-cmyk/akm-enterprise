export type AuthProfile={
  access_token:string;user_id:number;full_name:string;username:string;
  role:string;role_label:string;library_id:number|null;library_name:string;
  must_change_password:boolean;
};
export type Library={id:number;name:string;region_type:string;director:string;ict_head:string;ict_specialist:string;phone:string;email:string;address:string;website:string;telegram:string;internet_provider:string;internet_speed:string;status:string;score:number};
export type Asset={id:number;library_id:number;library_name:string;category:string;name:string;brand:string;model:string;inventory_number:string;serial_number:string;condition:string;lifecycle_status:string;room:string;responsible_person:string;ip_address:string;specifications:string;created_at:string};
