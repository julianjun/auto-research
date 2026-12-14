"""Native timed forward, backward and augmentation. No performance comparison."""
from dense_transfer.study import *
if __name__=='__main__':
    setup()
    import torch
    from nnunetv2.run.run_training import get_trainer_from_args
    tr=get_trainer_from_args('122','2d','all',device=torch.device('cuda'))
    tr.on_train_start();tr.on_epoch_start();tr.on_train_epoch_start()
    times=[]
    for i in range(60):
        torch.cuda.synchronize();s=time.monotonic()
        loss=tr.train_step(next(tr.dataloader_train))
        torch.cuda.synchronize();times.append(time.monotonic()-s)
        if i%10==9:print(i,loss,np.mean(times[-10:]))
    med=float(np.median(times[10:]));avg=float(np.mean(times[10:]))
    total=tr.num_epochs*tr.num_iterations_per_epoch
    row=dict(batch=tr.batch_size,step_seconds=avg,median=med,epochs=tr.num_epochs,steps=total,hours=avg*total/3600,peak_mb=torch.cuda.max_memory_allocated()/1048576)
    print(row);table(OUT/'timing.csv',[row]);metrics(**row)
    for loader in [tr.dataloader_train,tr.dataloader_val]:
        if hasattr(loader,'_finish'):loader._finish()
